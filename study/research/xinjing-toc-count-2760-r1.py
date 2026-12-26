"""Audit visible electronic navigation and catalogue count units, not original chapters."""
from collections import Counter
from itertools import product

STARTS = [5, 29, 62, 89, 126, 157, 189, 222, 244]
LIBO_GROUPS = [3, 4, 2, 3, 6, 7, 4, 1]
QI_GROUP_COUNTS = [[9, 9, 2], [3, 5, 12, 10], [13, 10], [12, 15, 6],
                   [4, 2, 6, 5, 4, 2], [3, 1, 3, 4, 6, 4], [7, 6, 3, 11], [16, 4]]
libo = [b - a - 1 - g for a, b, g in zip(STARTS, STARTS[1:], LIBO_GROUPS)]
qi = [sum(x) for x in QI_GROUP_COUNTS]
assert libo == [20, 28, 24, 33, 24, 24, 28, 20]
assert qi == [20, 30, 23, 33, 23, 21, 27, 20]
assert 4 + 8 + sum(LIBO_GROUPS) + sum(libo) == 243
assert sum(libo) == 201 and sum(qi) == 197
assert sum(LIBO_GROUPS) == 30
# The final four titles are listed separately in the Q table of contents.
assert sum(len(x) for x in QI_GROUP_COUNTS) - 1 == 29
assert [a-b for a, b in zip(libo, qi)] == [0, -2, 1, 0, 1, 3, 1, 0]
print('PASS: visible leaf-title totals Libo=201, Q=197; not an original-text count')

# Independent pair-count identity for the earlier relocation-reference audit.
groups = [{0, 2, 6, 8}, {4, 10}, {3, 9}, {5, 11}, {1, 7}]
assert set.union(*groups) == set(range(12))
assert sum(map(len, groups)) == 12
k = {x: i for i, g in enumerate(groups) for x in g}
c = Counter('same_palace' if a == b else 'same_group_only' if k[a] == k[b] else 'different_group'
            for a, b in product(range(12), repeat=2))
assert {name: n*144 for name, n in c.items()} == {'same_palace': 1728, 'same_group_only': 2880, 'different_group': 16128}
print('PASS: two-output pair identity independently agrees with SESSION-2759')
