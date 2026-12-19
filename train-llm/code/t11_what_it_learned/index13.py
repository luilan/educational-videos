"""Build a sorted index of every 13-token window of the training data (a 64-bit hash per window).

    python index13.py [TRAIN_BIN] [OUT_NPY]   # ~10 minutes, ~10 GB of RAM at peak; writes a 4.4 GB file

Used by learned.py to check whether generated text repeats the training data word for word.
"""
import sys

import numpy as np

TRAIN = sys.argv[1] if len(sys.argv) > 1 else "/data/videos/datasets/tinystories/tok4096/train.bin"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/data/videos/datasets/tinystories/tok4096/train13.npy"
K = 13
P = np.uint64(1000003)
t = np.memmap(TRAIN, dtype=np.uint16, mode="r")
n = len(t) - K + 1
h = np.zeros(n, dtype=np.uint64)
for k in range(K):
    h *= P
    h += t[k:k + n].astype(np.uint64)
    print("window position", k, flush=True)
h.sort()
np.save(OUT, h)
print(f"{n:,} windows indexed", flush=True)
