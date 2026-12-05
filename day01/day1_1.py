from collections import Counter
from math import prod

INPUT_DIR = "/home/tom/Developpement/AdventOfCode2026/inputs"

with open(f"{INPUT_DIR}/d1_p1.txt") as f:
    data = f.read().splitlines()

c = Counter(data)
three_most_commons = [int(id) for id, _ in c.most_common(3)]
print("Product of three most commons: ", prod(three_most_commons))
