#!/usr/bin/env python3
"""Haar Wavelet - Forward and inverse discrete wavelet transform."""
import sys, math

def haar_forward(data):
    n = len(data); output = list(data); length = n
    while length > 1:
        half = length // 2
        temp = [0.0] * length
        for i in range(half):
            temp[i] = (output[2*i] + output[2*i+1]) / math.sqrt(2)
            temp[half+i] = (output[2*i] - output[2*i+1]) / math.sqrt(2)
        output[:length] = temp; length = half
    return output

def haar_inverse(data):
    n = len(data); output = list(data); length = 2
    while length <= n:
        half = length // 2; temp = [0.0] * length
        for i in range(half):
            temp[2*i] = (output[i] + output[half+i]) / math.sqrt(2)
            temp[2*i+1] = (output[i] - output[half+i]) / math.sqrt(2)
        output[:length] = temp; length *= 2
    return output

def compress(coeffs, keep_ratio=0.5):
    n = len(coeffs); threshold = sorted(abs(c) for c in coeffs)[int(n*(1-keep_ratio))]
    return [c if abs(c) >= threshold else 0 for c in coeffs]

def main():
    signal = [4, 6, 10, 12, 8, 6, 5, 5]
    print(f"=== Haar Wavelet ===\n")
    print(f"Signal:       {signal}")
    coeffs = haar_forward(signal)
    print(f"Coefficients: {[round(c,3) for c in coeffs]}")
    recovered = haar_inverse(coeffs)
    print(f"Recovered:    {[round(r,3) for r in recovered]}")
    comp = compress(coeffs, 0.5)
    nonzero = sum(1 for c in comp if c != 0)
    print(f"\nCompressed (50%): {nonzero}/{len(comp)} coefficients kept")
    rec_comp = haar_inverse(comp)
    err = math.sqrt(sum((signal[i]-rec_comp[i])**2 for i in range(len(signal)))/len(signal))
    print(f"RMSE: {err:.4f}")

if __name__ == "__main__":
    main()
