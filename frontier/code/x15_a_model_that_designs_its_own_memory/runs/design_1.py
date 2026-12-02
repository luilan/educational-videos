import re
from collections import deque

def _sing(w):
    w = w.lower()
    return w[:-1] if w.endswith("s") and len(w) > 3 else w

def _fmt(x):
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return ("%.4f" % x).rstrip("0").rstrip(".")

class Memory:
    def __init__(self):
        self.rules = {}      # (a, b) -> rate: 1 a = rate b
        self.changed = set()
        self.examples = {}   # (src, dst) -> last feedback line

    def _edges(self):
        g = {}
        for (a, b), r in self.rules.items():
            g.setdefault(a, []).append((b, r, (a, b), False))
            g.setdefault(b, []).append((a, 1.0 / r, (a, b), True))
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
            for v, r, key, rev in g.get(u, []):
                if v not in prev:
                    prev[v] = (u, r, key, rev)
                    dq.append(v)
        if dst not in prev:
            return None
        steps = []
        cur = dst
        while prev[cur] is not None:
            u, r, key, rev = prev[cur]
            steps.append((u, cur, r, key, rev))
            cur = u
        return steps[::-1]

    def recall(self, task):
        q = task["question"]
        m = re.search(r"how many ([a-z]+) (?:is|are|in) ([\d.]+) ([a-z]+)", q.lower())
        if not m:
            return []
        dst, src = _sing(m.group(1)), _sing(m.group(3))
        path = self._path(src, dst)
        if not path:
            return ["Use the rule '1 X = N Y': the number of Ys = the number of Xs times N."]
        lines = []
        total = 1.0
        for u, v, r, key, rev in path:
            a, b = key
            note = " (updated rule, use this new value)" if key in self.changed else ""
            lines.append(("Rule: 1 %s = %s %ss." % (a, _fmt(self.rules[key]), b)) + note)
            total *= r
        if len(path) > 1 or path[0][4]:
            lines.append("So 1 %s = %s %ss." % (src, _fmt(total), dst))
        lines.append("Method: number of %ss = number of %ss x %s." % (dst, src, _fmt(total)))
        return [l[:200] for l in lines[:8]]

    def store(self, task):
        fb = task.get("feedback", "")
        for a, n, b in re.findall(r"1 ([a-zA-Z]+) = ([\d.]+) ([a-zA-Z]+)", fb):
            key = (_sing(a), _sing(b))
            try:
                val = float(n)
            except ValueError:
                continue
            if val == 0:
                continue
            if key in self.rules and abs(self.rules[key] - val) > 1e-9:
                self.changed.add(key)
            self.rules[key] = val
            rk = (key[1], key[0])
            if rk in self.rules and key != rk:
                del self.rules[rk]
