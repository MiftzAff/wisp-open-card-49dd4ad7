from itertools import groupby
s="wwiiisssppp ggolllf"
print("".join(f"{len(list(g))}{c}"for c,g in groupby(s)))
