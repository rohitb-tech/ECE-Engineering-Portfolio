[Portfolio](../README.md) · [Source](bpsk.py) · [Run log](../13-Technical-Documentation/results.txt)

# BPSK error rate in AWGN

Map bits to −1 or +1. For linear Eb/N0 equal to γ, add real Gaussian noise with variance 1/(2γ). Detect at zero and compare with 0.5 erfc(√γ).



## Run from this folder

```sh
python bpsk.py
```

## Verification

At 0, 3 and 6 dB the observed BER was 0.07776, 0.02238 and 0.00238 over 50,000 bits per point. Each estimate was within five theoretical standard errors.

## Lab exercise

Increase the bit count for rare errors. This seed-controlled baseband simulation assumes perfect synchronization and excludes fading.
