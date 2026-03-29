import argparse, math

def haar_forward(data):
    n = len(data)
    output = data[:]
    length = n
    while length > 1:
        half = length // 2
        temp = [0.0] * length
        for i in range(half):
            temp[i] = (output[2*i] + output[2*i+1]) / math.sqrt(2)
            temp[half+i] = (output[2*i] - output[2*i+1]) / math.sqrt(2)
        output[:length] = temp
        length = half
    return output

def haar_inverse(data):
    n = len(data)
    output = data[:]
    length = 2
    while length <= n:
        half = length // 2
        temp = [0.0] * length
        for i in range(half):
            temp[2*i] = (output[i] + output[half+i]) / math.sqrt(2)
            temp[2*i+1] = (output[i] - output[half+i]) / math.sqrt(2)
        output[:length] = temp
        length *= 2
    return output

def main():
    p = argparse.ArgumentParser(description="Haar wavelet transform")
    sub = p.add_subparsers(dest="cmd")
    sub.add_parser("forward").add_argument("values", nargs="+", type=float)
    sub.add_parser("inverse").add_argument("values", nargs="+", type=float)
    sub.add_parser("demo")
    args = p.parse_args()
    if args.cmd == "forward":
        result = haar_forward(args.values)
        print(" ".join(f"{v:.4f}" for v in result))
    elif args.cmd == "inverse":
        result = haar_inverse(args.values)
        print(" ".join(f"{v:.4f}" for v in result))
    elif args.cmd == "demo":
        data = [1, 2, 3, 4, 5, 6, 7, 8]
        fwd = haar_forward(data)
        inv = haar_inverse(fwd)
        print(f"Original:    {data}")
        print(f"Forward:     {[round(v, 4) for v in fwd]}")
        print(f"Inverse:     {[round(v, 4) for v in inv]}")
    else: p.print_help()

if __name__ == "__main__":
    main()
