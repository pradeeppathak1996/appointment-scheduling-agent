import os
from typing import List
import numpy as np

def embed_texts(texts: List[str]):
    """
    Returns a list of fixed-size vectors for given texts.
    This naive implementation uses a deterministic hash-based vector for demo purposes.
    """
    vecs = []
    for t in texts:
        h = abs(hash(t)) % (10**8)
        v = [(h >> (i*8)) & 255 for i in range(16)]
        vecs.append([float(x)/255.0 for x in v])
    return np.array(vecs)
