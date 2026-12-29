from math import pi, hypot, atan, degrees, log10, isclose

R, C = 10000, 100e-9
fc = 1 / (2 * pi * R * C)


def response(f):
    x = 2 * pi * f * R * C
    return -20 * log10(hypot(1, x)), -degrees(atan(x))


if __name__ == "__main__":
    assert isclose(response(fc)[0], -3.0103, abs_tol=0.0001)
    assert isclose(response(fc)[1], -45)
    for f in (fc / 10, fc, fc * 10):
        gain, angle = response(f)
        print(f"{f:.3f} Hz  {gain:.3f} dB  {angle:.2f} deg")
