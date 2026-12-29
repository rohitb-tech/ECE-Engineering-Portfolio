[Portfolio](../README.md) · [Source](check_nets.py) · [Run log](../13-Technical-Documentation/results.txt)

# RC filter board planning

The [net table](nets.csv) maps two connectors, R1 and a non-polarized C1 to the [analog filter](../05-Analog-Electronics/README.md). R1 pad 1 is on the left. C1 pad 1 is at the top.

![RC layout](placement.svg)

## Run from this folder

```sh
python check_nets.py
```

## Verification

The connectivity check matched eight pad assignments across three nets. It checks the CSV against the intended circuit.

## Lab exercise

Before fabrication, select footprints from actual component dimensions, route in PCB CAD, check clearances and run ERC and DRC. This is a placement study with no manufacturing files.
