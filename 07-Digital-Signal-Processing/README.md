[Portfolio](../README.md) · [Source](filter.py) · [Run log](../13-Technical-Documentation/results.txt)

# Two-tap FIR noise rejection

Sample a 5 Hz sine at 200 Hz. Add an alternating ±0.4 disturbance at Nyquist. Averaging adjacent samples cancels the disturbance and introduces a half-sample delay.



## Run from this folder

```sh
python filter.py
```

## Verification

RMS error fell from 0.40000 to 0.05534 across 199 aligned output indices. The residual includes the timing shift.

## Lab exercise

Plot samples.csv after running the script. Replace the alternating component with lower-frequency noise and reconsider the expected error bound.
