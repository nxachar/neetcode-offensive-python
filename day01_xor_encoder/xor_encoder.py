import sys


if len(sys.argv) != 4:
    print("4 args for proper usage filename input key output")
    sys.exit(1)

inputfile = sys.argv[1]
hex_string = sys.argv[2]
outputfile = sys.argv[3]

verificationfile = "verify.tmp"

key = bytes.fromhex(hex_string[2:])

def xor_data(inputfile, key, outputfile):
    with open(inputfile, "rb") as f:
        data = f.read()
        result = [data[i] ^ key[i % len(key)] for i in range(len(data))]

    encoded_data = bytes(result)

    with open(outputfile, "wb") as f:
        f.write(encoded_data)

    print(f"{len(key)} bytes is the key length")
    print(f"{len(data)} bytes is the input file size")
    print(f"{len(encoded_data)} bytes is the output file size")

    input_hex = " ".join([f"{b:02x}" for b in data[:16]])
    output_hex = " ".join([f"{b:02x}" for b in encoded_data[:16]])

    print(f"first 16 input bytes are {input_hex}")
    print(f"first 16 output bytes are {output_hex}")

    return encoded_data

encoded = xor_data(inputfile, key, outputfile)

with open(inputfile, "rb") as f:
    original = f.read()

decoded = xor_data(outputfile, key, verificationfile)

if original == decoded:
    print("Round-trip verification: PASS")