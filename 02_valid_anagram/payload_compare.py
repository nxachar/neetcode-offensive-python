import sys

#usage python3 payload_compare.py <file1> <file2>

if len(sys.argv) != 3:
    print("4 args for proper usage filename input1 input2 ")
    sys.exit(1)

b1 = sys.argv[1]
b2 = sys.argv[2]

def dict_func(inputfile):

    with open(inputfile, "rb") as f: #read as bytes
        b_data = f.read()

        b_count = {}

        for b in b_data:
            b_count[b] = b_count.get(b, 0) + 1 #construct dictionary for comparison

        return b_count

countb1 = dict_func(b1)
countb2 = dict_func(b2)

if countb1 == countb2:
    print("files are byte anagrams")

else:
    seen = set()
    uncommon = set()
    for x in countb1:
        if x in countb2:
            seen.add(x)
        else:
            uncommon.add(x)
    for y in countb2:
        if y in countb1:
            seen.add(y)
        else:
            uncommon.add(y)

    print(f"uncommon bytes are {uncommon}")

print(f"[*] Top 5 bytes in {b1}:")
for byte, count in sorted(countb1.items(), key=lambda x: x[1], reverse=True)[:5]:
    print(f"  0x{byte:02x} — {count} times")

print(f"[*] Top 5 bytes in {b2}:")
for byte, count in sorted(countb2.items(), key=lambda x: x[1], reverse=True)[:5]:
    print(f"  0x{byte:02x} — {count} times")





        






    


    