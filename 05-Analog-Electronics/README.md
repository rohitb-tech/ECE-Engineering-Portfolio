[Portfolio](../README.md) · [Source](response.py) · [Run log](../13-Technical-Documentation/results.txt)

# RC low-pass response

A 10 kΩ series resistor feeds a 100 nF capacitor to ground. Take the output across the capacitor. The ideal unloaded transfer function is 1/(1+j2πfRC).



## Run from this folder

```sh
python response.py
```

## Verification

The analytic response at 159.155 Hz is −3.010 dB and −45°. The [SPICE deck](lowpass.cir) is ready for a separate AC sweep.

## Lab exercise

With ngspice run `ngspice -b lowpass.cir`. Compare the two rows nearest cutoff. Double C and predict how the corner shifts. The calculation assumes zero source resistance and no output loading.
