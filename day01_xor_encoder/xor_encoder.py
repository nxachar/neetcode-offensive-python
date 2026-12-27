import sys


if len(sys.argv) != 4:
    print("4 args for proper usage filename input key output")
    sys.exit(1)

inputfile = sys.argv[1]
hex_string = sys.argv[2]
outputfile = sys.argv[3]

verificationfile = "verify.tmp"

key_bytes = bytes.fromhex(hex_string[2:])

def xor_data(inputfile, key_bytes, outputfile):
    result = []
    with open(inputfile, "rb") as f:
        data = f.read()
        size_input = len(data)    
        for i in range(len(data)):
            key_byte = key_bytes[i % len(key_bytes)]    
            result.append(data[i] ^ key_byte)

    encoded_data = bytes(result)

    with open(outputfile, "wb") as f:
            f.write(encoded_data)

    print(f"{len(key_bytes)} bytes is the key length")
    print(f"{len(data)} bytes is the input file size")
    print(f"{len(encoded_data)} bytes is the output file size")

    return encoded_data

encoded = xor_data(inputfile, key_bytes, outputfile)

decoded = xor_data(outputfile, key_bytes, verificationfile)

with open(inputfile, "rb") as f:
    original = f.read()

if original == decoded:
    print("Round-trip verification: PASS")
else:
    print("Round-trip verification: FAIL")
