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

_HINT = "Use the rule '1 X = N Y': the number of Ys = the number of Xs times N."

class Memory:
    def __init__(self):
        self.rules = {}
        self.changed = set()
        self.last_seen = {}

    def _set(self, key, val, t):
        if val <= 0 or key[0] == key[1]:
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

    def _edges(self):
        g = {}
        for (a, b), r in self.rules.items():
            g.setdefault(a, []).append((b, r, (a, b)))
            g.setdefault(b, []).append((a, 1.0 / r, (a, b)))
        return g

    def _path(self, src, dst):
        g = self._edges()
        if src not in g or dst not in g:
            return None
        prev = {src: None}
        dq = deque([src])
        while dq:
            u = dq.popleft()
            if u == dst:
                break
            for v, r, key in g.get(u, []):
                if v not in prev:
                    prev[v] = (u, r, key)
                    dq.append(v)
        if dst not in prev:
            return None
        steps = []
        cur = dst
        while prev[cur] is not None:
            u, r, key = prev[cur]
            steps.append((r, key))
            cur = u
        return steps[::-1]

    def recall(self, task):
        p = _parse_q(task.get("question", ""))
        if not p:
            return [_HINT]
        src, qty, dst = p
        path = self._path(src, dst)
        if not path:
            return [_HINT]
        lines = []
        total = 1.0
        for r, key in path:
            a, b = key
            note = " (rule was updated; use this new value)" if key in self.changed else ""
            lines.append("Rule: 1 %s = %s %ss.%s" % (a, _fmt(self.rules[key]), b, note))
            total *= r
        if abs(total - round(total)) < 1e-9 or total >= 1:
            if len(path) > 1 or abs(total - self.rules.get((src, dst), -1)) > 1e-9:
                lines.append("So 1 %s = %s %ss." % (src, _fmt(total), dst))
            lines.append("Method: number of %ss = number of %ss x %s." % (dst, src, _fmt(total)))
            lines.append("So compute: %s x %s" % (_fmt(qty), _fmt(total)))
        else:
            inv = 1.0 / total
            lines.append("So 1 %s = %s %ss." % (dst, _fmt(inv), src))
            lines.append("Method: number of %ss = number of %ss / %s." % (dst, src, _fmt(inv)))
            lines.append("So compute: %s / %s" % (_fmt(qty), _fmt(inv)))
        return [l[:200] for l in lines[:8]]

    def store(self, task):
        t = task.get("t", 0)
        fb = task.get("feedback", "") or ""
        found = re.findall(r"1 ([a-zA-Z]+) = ([\d.]+) ([a-zA-Z]+)", fb)
        for a, n, b in found:
            try:
                val = float(n.rstrip("."))
            except ValueError:
                continue
            self._set((_sing(a), _sing(b)), val, t)
        p = _parse_q(task.get("question", ""))
        m = re.search(r"answer (?:was|is)\s*:?\s*([\d.]+)", fb.lower())
        if p and m:
            src, qty, dst = p
            try:
                ans = float(m.group(1).rstrip("."))
            except ValueError:
                return
            if qty <= 0 or ans <= 0:
                return
            rate = ans / qty
            if not found:
                self._set((src, dst), rate, t)
            elif len(found) == 1:
                a, n, b = found[0]
                k = (_sing(a), _sing(b))
                if k == (src, dst):
                    try:
                        if abs(float(n.rstrip(".")) - rate) > 1e-9:
                            self._set(k, rate, t)
                    except ValueError:
                        pass
                elif k == (dst, src):
                    try:
                        if abs(float(n.rstrip(".")) - 1.0 / rate) > 1e-9:
                            self._set(k, 1.0 / rate, t)
                    except ValueError:
                        pass
