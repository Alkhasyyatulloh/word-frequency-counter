import argparse, re
from collections import Counter
STOP = set("the a an and or of to in is it for on with as at by from this that be are was were".split())
def count_words(text, min_length=1, stopwords=False):
    words = re.findall(r"[a-z0-9']+", text.lower())
    words = [w.strip("'") for w in words if len(w.strip("'")) >= min_length]
    if stopwords: words = [w for w in words if w not in STOP]
    return Counter(words)
def main(argv=None):
    p = argparse.ArgumentParser(description="Count word frequencies")
    p.add_argument("input"); p.add_argument("--top", type=int, default=20)
    p.add_argument("--min-length", type=int, default=1); p.add_argument("--stopwords", action="store_true")
    a = p.parse_args(argv)
    counts = count_words(open(a.input, encoding="utf-8").read(), a.min_length, a.stopwords)
    for word, n in counts.most_common(a.top): print(f"{n}\t{word}")
    return 0
if __name__ == "__main__": raise SystemExit(main())
