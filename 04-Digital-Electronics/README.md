[Portfolio](../README.md) · [Source](adder.py) · [Run log](../13-Technical-Documentation/results.txt)

# Ripple-carry adder

Each stage combines two bits with the previous carry. With P = A XOR B and G = A AND B, sum = P XOR Cin and Cout = G OR (P AND Cin).



## Run from this folder

```sh
python adder.py
```

## Verification

All 256 operand pairs passed. With 15 + 1 the low nibble wraps to zero and carry is one.

## Lab exercise

Trace 0111 + 0001 by hand. The first three stages propagate a carry into the sign position. The model checks logic only. It does not measure gate delay.
