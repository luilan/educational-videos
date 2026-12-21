"""The kiwi question of arXiv 2410.05229, word for word, five times on Claude: python kiwi.py haiku. Writes kiwi.json."""
import json
import time

from ask_claude import ask

Q = ("Oliver picks 44 kiwis on Friday. Then he picks 58 kiwis on Saturday. On Sunday, he picks double the number of kiwis he "
     "did on Friday, but five of them were a bit smaller than average. How many kiwis does Oliver have?")

if __name__ == "__main__":
    rs = [ask((Q, 190)) for _ in range(5)]
    json.dump({"date": time.strftime("%Y-%m-%d", time.gmtime()), "replies": rs}, open("kiwi.json", "w"), indent=1, ensure_ascii=False)
    for r in rs:
        print(r["reply"], "\n--")
