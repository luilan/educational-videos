import re
from collections import deque

def _sing(w):
    w = w.lower()
    return w[:-1] if w.endswith("s") and len(w) > 3 else w

def _fmt(x):
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return ("%.4f" % x).rstrip("0").rstrip(".")

_QPATS = [
    r"how many ([a-z]+) (?:is|are|in|make|equals?)\s+([\d.]+) ([a-z]+)",
    r"how many ([a-z]+) (?:are )?(?:there )?in ([\d.]+) ([a-z]+)",
    r"convert ([\d.]+) ([a-z]+) (?:to|into) ([a-z]+)",
    r"([\d.]+) ([a-z]+) (?:is|=|equals) how many ([a-z]+)",
]

def _parse_q(q):
    q = (q or "").lower()
    for i, p in enumerate(_QPATS):
        m = re.search(p, q)
        if m:
            try:
                if i < 2:
                    return _sing(m.group(3)), float(m.group(2).rstrip(".")), _sing(m.group(1))
                return _sing(m.group(2)), float(m.group(1).rstrip(".")), _sing(m.group(3))
            except ValueError:
                return None
    return None

def _num(s):
    try:
        return float(s.rstrip("."))
    except ValueError:
        return None

_HINT = "Use the rule '1 X = N Y': the number of Ys = the number of Xs times N."

class Memory:
    def __init__(self):
        self.rules = {}
        self.changed = set()
        self.last_seen = {}
        self.shortcuts = {}  # (src,dst) -> (rate, t) from multi-step answers

    def _set(self, key, val, t):
        if val is None or val <= 0 or key[0] == key[1]:
            return
        rk = (key[1], key[0])
        if rk in self.rules and key not in self.rules:
            old = 1.0 / self.rules[rk]
            if abs(old - val) > 1e-9:
                self.changed.add(key)
            del self.rules[rk]
            self.last_seen.pop(rk, None)
        elif key in self.rules and abs(self.rules[key] - val) > 1e-9:
            self.changed.add(key)
        self.rules[key] = val
        self.last_seen[key] = t

    def _seen(self, key):
        if key in self.last_seen:
            return self.last_seen[key]
        return self.last_seen.get((key[1], key[0]), -1)

    def _path(self, src, dst, now):
        g = {}
        for (a, b), r in self.rules.items():
            ts = self.last_seen.get((a, b), -1)
            g.setdefault(a, []).append((b, r, (a, b), ts))
            g.setdefault(b, []).append((a, 1.0 / r, (a, b), ts))
        if src not in g or dst not in g:
            return None, None
        def cost(ts):
            return 1.0 + (3.0 if (now >= 120 and ts < 120) else 0.0)
        dist = {src: 0.0}
        prev = {src: None}
        todo = set([src])
        done = set()
        while todo:
            u = min(todo, key=lambda x: dist[x])
            todo.discard(u)
            done.add(u)
            if u == dst:
                break
            for v, r, key, ts in g.get(u, []):
                if v in done:
                    continue
                nd = dist[u] + cost(ts)
                if v not in dist or nd < dist[v] - 1e-12:
                    dist[v] = nd
                    prev[v] = (u, r, key)
                    todo.add(v)
        if dst not in prev:
            return None, None
        steps = []
        cur = dst
        while prev[cur] is not None:
            u, r, key = prev[cur]
            steps.append((r, key))
            cur = u
        return steps[::-1], dist[dst]

    def recall(self, task):
        now = task.get("t", 0)
        p = _parse_q(task.get("question", ""))
        if not p:
            return [_HINT]
        src, qty, dst = p
        path, pcost = self._path(src, dst, now)
        sc = self.shortcuts.get((src, dst))
        use_sc = False
        if sc is not None:
            sc_cost = 1.0 + (3.0 if (now >= 120 and sc[1] < 120) else 0.0)
            if path is None:
                use_sc = True
            elif len(path) > 1:
                newest = max(self._seen(k) for _, k in path)
                if sc[1] >= newest or sc_cost < pcost:
                    use_sc = True
        lines = []
        if use_sc:
            total = sc[0]
            lines.append("Known: 1 %s = %s %ss." % (src, _fmt(total), dst))
        elif path:
            total = 1.0
            for r, key in path:
                a, b = key
                note = " (rule was updated; use this new value)" if key in self.changed else ""
                lines.append("Rule: 1 %s = %s %ss.%s" % (a, _fmt(self.rules[key]), b, note))
                total *= r
        else:
            return [_HINT]
        if abs(total - round(total)) < 1e-9 or total >= 1:
            if not use_sc and (len(path) > 1 or abs(total - self.rules.get((src, dst), -1)) > 1e-9):
                lines.append("So 1 %s = %s %ss." % (src, _fmt(total), dst))
            lines.append("Method: number of %ss = number of %ss x %s." % (dst, src, _fmt(total)))
            lines.append("So compute: %s x %s" % (_fmt(qty), _fmt(total)))
        else:
            inv = 1.0 / total
            lines.append("So 1 %s = %s %ss." % (dst, _fmt(inv), src))
            lines.append("Method: number of %ss = number of %ss / %s." % (dst, src, _fmt(inv)))
            lines.append("So compute: %s / %s" % (_fmt(qty), _fmt(inv)))
        return [l[:200] for l in lines[:8]]

    def _orient(self, rules, src, dst):
        cur = src
        left = list(rules)
        out = []
        while left:
            hit = None
            for i, (k, v) in enumerate(left):
                if k[0] == cur:
                    hit = (i, k, v, True)
                    break
                if k[1] == cur:
                    hit = (i, k, v, False)
                    break
            if hit is None:
                return None
            i, k, v, fw = hit
            out.append((k, v, fw))
            cur = k[1] if fw else k[0]
            left.pop(i)
        return out if cur == dst else None

    def store(self, task):
        t = task.get("t", 0)
        fb = task.get("feedback", "") or ""
        found = []
        for a, n, b in re.findall(r"1 ([a-zA-Z]+) = ([\d.]+) ([a-zA-Z]+)", fb):
            v = _num(n)
            if v is not None and v > 0:
                found.append(((_sing(a), _sing(b)), v))
        p = _parse_q(task.get("question", ""))
        m = re.search(r"answer (?:was|is)\s*:?\s*([\d.]+)", fb.lower())
        rate = None
        if p and m:
            src, qty, dst = p
            ans = _num(m.group(1))
            if ans and qty > 0 and ans > 0:
                rate = ans / qty
        if rate is None:
            for k, v in found:
                self._set(k, v, t)
            return
        if not found:
            self._set((src, dst), rate, t)
            return
        if len(found) == 1:
            k, v = found[0]
            if k == (src, dst):
                self._set(k, rate, t)
            elif k == (dst, src):
                self._set(k, 1.0 / rate, t)
            else:
                self._set(k, v, t)
                self.shortcuts[(src, dst)] = (rate, t)
                self.shortcuts[(dst, src)] = (1.0 / rate, t)
            return
        # multi-step: remember the composite as a shortcut
        self.shortcuts[(src, dst)] = (rate, t)
        self.shortcuts[(dst, src)] = (1.0 / rate, t)
        chain = self._orient(found, src, dst)
        if chain is None:
            for k, v in found:
                self._set(k, v, t)
            return
        prod = 1.0
        for k, v, fw in chain:
            prod *= v if fw else 1.0 / v
        if abs(prod - rate) <= 1e-6 * max(1.0, rate) or len(chain) != 2:
            for k, v in found:
                self._set(k, v, t)
            return
        (k1, v1, f1), (k2, v2, f2) = chain
        s1, s2 = self._seen(k1), self._seen(k2)
        if s1 >= s2:
            keep, fix = (k1, v1, f1), (k2, v2, f2)
        else:
            keep, fix = (k2, v2, f2), (k1, v1, f1)
        kk, kv, kf = keep
        fk, fv, ff = fix
        keep_rate = kv if kf else 1.0 / kv
        fix_rate = rate / keep_rate
        new_v = fix_rate if ff else 1.0 / fix_rate
        self._set(kk, kv, t)
        self._set(fk, new_v, t)
