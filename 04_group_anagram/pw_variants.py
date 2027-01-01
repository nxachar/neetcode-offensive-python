import sys
import os

if len(sys.argv) != 2:
    print("usage python3 pw_variants.py passwordfile enter full paths")
    sys.exit(1)

inputfile = sys.argv[1]

def group_anagram(inputfile):
    with open(inputfile, "r") as f:
        data = f.read().splitlines()

        groups = {}
        for password in data:
            key = tuple(sorted(password))
            if key not in groups:
                groups[key] = []
            groups[key].append(password)

        return groups

result = group_anagram(inputfile)

variant_groups = [group for group in result.values() if len(group) >= 2]
print(variant_groups)

total = len(result)
print(total)







        

