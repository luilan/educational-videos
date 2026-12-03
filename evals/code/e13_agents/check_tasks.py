"""Check that the hidden tests of every task pass with a reference solution."""
import os
import tempfile

from agent import run_tests
from agent_tasks import TASKS

REF = {
    "median": ("stats.py", "def median(xs):\n    if not xs:\n        return None\n    s = sorted(xs); n = len(s)\n    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2\n"),
    "duration": ("duration.py", "import re\ndef minutes(text):\n    if text == '':\n        return 0\n    m = re.fullmatch(r'(?:(\\d+)h)?(?:(\\d+)m)?', text)\n    if not m or not (m.group(1) or m.group(2)):\n        raise ValueError(text)\n    return int(m.group(1) or 0) * 60 + int(m.group(2) or 0)\n"),
    "roman": ("roman.py", "def roman(n):\n    out = ''\n    for v, s in [(1000,'M'),(900,'CM'),(500,'D'),(400,'CD'),(100,'C'),(90,'XC'),(50,'L'),(40,'XL'),(10,'X'),(9,'IX'),(5,'V'),(4,'IV'),(1,'I')]:\n        while n >= v:\n            out += s; n -= v\n    return out\n"),
    "top_words": ("words.py", "def top_words(text, k=3):\n    c = {}\n    for w in text.split():\n        w = w.strip('.,!?;:').lower()\n        if w:\n            c[w] = c.get(w, 0) + 1\n    return sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[:k]\n"),
    "phone": ("phone.py", "def normalize(phone):\n    out = ''\n    for c in phone:\n        if c.isdigit():\n            out += c\n        elif c not in ' +-().':\n            raise ValueError(phone)\n    return out\n"),
    "intervals": ("intervals.py", "def merge(intervals):\n    out = []\n    for a, b in sorted(intervals):\n        if out and a <= out[-1][1]:\n            out[-1][1] = max(out[-1][1], b)\n        else:\n            out.append([a, b])\n    return out\n"),
    "chunks": ("chunks.py", "def chunks(xs, n):\n    if not isinstance(n, int) or n <= 0:\n        raise ValueError(n)\n    return [xs[i:i + n] for i in range(0, len(xs), n)]\n"),
    "title_case": ("titles.py", "SMALL = {'a','an','the','of','in','and','or'}\ndef title_case(s):\n    w = s.split(' ')\n    return ' '.join(x.capitalize() if i in (0, len(w) - 1) or x not in SMALL else x for i, x in enumerate(w))\n"),
    "days": ("dates.py", "from datetime import date\ndef days_between(a, b):\n    return abs((date.fromisoformat(b) - date.fromisoformat(a)).days)\n"),
    "money": ("money.py", "from decimal import Decimal, ROUND_HALF_UP\ndef money(x):\n    d = Decimal(str(x)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)\n    return f'{d:,.2f}'\n"),
}

if __name__ == "__main__":
    for t in TASKS:
        d = tempfile.mkdtemp()
        name, code = REF[t["name"]]
        open(os.path.join(d, name), "w").write(code)
        print(t["name"], run_tests(d, t["tests"])[0])
