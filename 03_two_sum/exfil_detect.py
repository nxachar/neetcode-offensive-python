import sys
import os

if len(sys.argv) != 3:
    print("usage python3 exfil_detect.py <directory> <file_size> enter full paths")
    sys.exit(1)

inputdir = sys.argv[1]
target = int(sys.argv[2])


def two_sum(inputdir, target):
    seen = {}
    files = os.listdir(inputdir)          # list of filenames
    for i, file in enumerate(files):
        path = os.path.join(inputdir, file)
        size = os.path.getsize(path)

        complement = target - size

        if complement in seen:
            print(f"matching {file} {size}")
            return [seen[complement], file]
        
        seen[size] = file

        
    print("no matching pairs found")
    return []


two_sum(inputdir, target)

