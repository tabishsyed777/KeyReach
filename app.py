"""Fit a one-dimensional key layout to empirical transition counts."""
from collections import Counter
from itertools import permutations

def cost(layout, sample):
    positions = {key: index for index, key in enumerate(layout)}
    return sum(abs(positions[a]-positions[b]) for a,b in zip(sample,sample[1:]))

def solve(data):
    if not isinstance(data, dict):
        raise ValueError("Expected an object with keys and sample")
    keys, sample = data.get("keys"), data.get("sample")
    if not isinstance(keys,str) or not 1 <= len(keys) <= 6 or len(set(keys)) != len(keys):
        raise ValueError("Supply 1 to 6 distinct key symbols")
    if not isinstance(sample,str) or not 1 <= len(sample) <= 50000 or set(sample)-set(keys):
        raise ValueError("Supply 1 to 50000 symbols from your keys")
    counts = Counter(zip(sample,sample[1:]))
    def score(layout):
        positions = {key: index for index,key in enumerate(layout)}
        return sum(n*abs(positions[a]-positions[b]) for (a,b),n in counts.items())
    # The first permutation is the supplied layout, preserving it on equal cost.
    layout = min(permutations(keys), key=score)
    return {"layout":"".join(layout), "travel":score(layout), "original_travel":score(keys)}

if __name__ == "__main__":
    import json
    import sys

    try:
        raw = sys.stdin.buffer.read(65537)
        if len(raw) > 65536:
            raise ValueError("Input exceeds 64 KiB")
        result = solve(json.loads(raw))
    except (ValueError, RecursionError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        sys.exit(2)
    print(json.dumps(result))
