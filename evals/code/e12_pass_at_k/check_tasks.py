"""Check that every test in tasks.py passes with a reference solution (so a failing sample is the model's fault)."""
from tasks import TASKS

REF = '''
def add_digits(n): return sum(int(c) for c in str(n))
def count_vowels(s): return sum(c in "aeiouAEIOU" for c in s)
def reverse_words(s): return " ".join(s.split(" ")[::-1])
def is_palindrome(s): return s.lower() == s.lower()[::-1]
def second_largest(xs): return sorted(set(xs))[-2]
def count_words(s): return len(s.split())
def fizz(n): return "FizzBuzz" if n % 15 == 0 else "Fizz" if n % 3 == 0 else "Buzz" if n % 5 == 0 else str(n)
def is_prime(n): return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
def running_sum(xs):
    out, t = [], 0
    for x in xs:
        t += x; out.append(t)
    return out
def dedupe(xs):
    out = []
    for x in xs:
        if x not in out: out.append(x)
    return out
def capitalize_words(s): return " ".join(w[:1].upper() + w[1:] for w in s.split(" "))
def gcd(a, b):
    while b: a, b = b, a % b
    return a
def flatten(xss): return [x for xs in xss for x in xs]
def count_char(s, c): return s.count(c)
def max_gap(xs): return max(b - a for a, b in zip(xs, xs[1:]))
def to_binary(n): return bin(n)[2:]
def middle(xs):
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2
def only_even(xs): return [x for x in xs if x % 2 == 0]
def caesar(s, k): return "".join(chr((ord(c) - 97 + k) % 26 + 97) if "a" <= c <= "z" else c for c in s)
def digits_desc(n): return int("".join(sorted(str(n), reverse=True)))
def vowel_first(words): return [w for w in words if w[:1].lower() in "aeiou" and w]
def triangle_type(a, b, c): return "equilateral" if a == b == c else "isosceles" if a == b or b == c or a == c else "scalene"
def pairs_sum(xs, t): return sum(1 for i in range(len(xs)) for j in range(i + 1, len(xs)) if xs[i] + xs[j] == t)
def longest_word(s):
    best = ""
    for w in s.split(" "):
        if len(w) > len(best): best = w
    return best
def clamp(x, lo, hi): return max(lo, min(hi, x))
def rle(s):
    out, i = "", 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]: j += 1
        out += s[i] + str(j - i); i = j
    return out
def is_sorted(xs): return all(a <= b for a, b in zip(xs, xs[1:]))
def count_upper(s): return sum(c.isupper() for c in s)
def nth_fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a
def anagram(a, b): return sorted(a.lower()) == sorted(b.lower())
'''

if __name__ == "__main__":
    env = {}
    exec(REF, env)
    bad = [(name, call) for name, _, tests in TASKS for call, want in tests if eval(call, env) != want]
    print("failing tests:", bad or "none")
