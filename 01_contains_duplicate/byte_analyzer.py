#python3 byte_analyzer.py <filename>

import sys

if len(sys.argv) != 2:
    print("1 arg for proper usage filename")
    sys.exit(1)

inputfile = sys.argv[1]

with open(inputfile,"rb") as f:
    shellcode = f.read()

    print(f"total bytes of shellcode = {len(shellcode)}")
    print(f"total unique bytes in shellcode = {len(set(shellcode))}")

    seen = set()
    repeated = set()

    for b in shellcode:
        if b in seen:
            repeated.add(b)
        seen.add(b)
    for b in repeated:
        print(f"  0x{b:02x}")

    print(f"repeated bytes = {repeated}")


    sizediff = len(shellcode) - len(set(shellcode))

    print(f"number of repeated bytes = {sizediff}")

    uniq_ratio = len(set(shellcode))/len(shellcode)

    print(f"uniqueness ratio = {uniq_ratio}")
    





