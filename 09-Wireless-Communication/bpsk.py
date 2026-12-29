"""Unit-energy BPSK, real additive white Gaussian noise, zero threshold."""
from math import erfc, sqrt
from random import Random

rng = Random(42)
n = 50000
for db in (0, 3, 6):
    ratio = 10**(db/10)
    sigma = sqrt(1/(2*ratio))
    errors = 0
    for _ in range(n):
        bit = rng.getrandbits(1)
        received = (2*bit - 1) + rng.gauss(0,sigma)
        errors += (received >= 0) != bit
    ber = errors/n
    theory = erfc(sqrt(ratio))/2
    assert abs(ber-theory) < 5*sqrt(theory*(1-theory)/n)
    print(f"{db} dB  errors={errors}  BER={ber:.5f}  theory={theory:.5f}")
