[Portfolio](../README.md) · [Source](tracker.py) · [Run log](../13-Technical-Documentation/results.txt)

# Line-following controller

Five binary sensors read left to right. A one marks the line. The centroid of the active positions from −2 to +2 drives a proportional correction around duty code 130.



## Run from this folder

```sh
python tracker.py
```

## Verification

All 32 patterns passed bounds and mirror-symmetry checks. A far-left detection gives (40, 220). No line and all sensors active both give a stop command.

## Lab exercise

Change the gain and retest the limits. Split lines can give a misleading centroid. This model produces command values only. It has no motor driver or physical feedback.
