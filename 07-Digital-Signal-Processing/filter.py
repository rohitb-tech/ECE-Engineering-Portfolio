"""Remove an alternating disturbance with a two-tap FIR."""
from math import sin, pi, sqrt, isclose
from pathlib import Path
import csv


def rms(x):
    return sqrt(sum(v*v for v in x) / len(x))


if __name__ == "__main__":
    clean = [sin(2*pi*5*n/200) for n in range(200)]
    noisy = [v + 0.4*(-1)**n for n, v in enumerate(clean)]
    filtered = [(a+b)/2 for a, b in zip(noisy, noisy[1:])]
    before = rms([x-y for x,y in zip(noisy[1:],clean[1:])])
    after = rms([x-y for x,y in zip(filtered,clean[1:])])
    assert isclose(before, 0.4) and after < 0.06
    print(f"RMS error {before:.5f} -> {after:.5f}")
    with Path(__file__).with_name("samples.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["sample", "clean", "noisy", "filtered"])
        w.writerows(zip(range(1,200),clean[1:],noisy[1:],filtered))
