import argparse

parser = argparse.ArgumentParser()

parser.add_argument("numbers", nargs="*", type=int)
parser.add_argument("-f", "--file")
parser.add_argument("-o", "--output")

args = parser.parse_args()

total = 0

if args.file:
    f = open(args.file, "r")
    lines = f.readlines()
    f.close()

    for line in lines:
        number = int(line.strip())
        total = total + number
else:
    for number in args.numbers:
        total = total + number

if args.output:
    out = open(args.output, "w")
    out.write(str(total))
    out.close()
else:
    print(total)
