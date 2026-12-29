[Portfolio](../README.md) · [Source](alu.v) · [Run log](../13-Technical-Documentation/results.txt)

# Four-bit ALU

Two unsigned operands feed a combinational unit. Opcodes 0 through 3 select addition, AND, OR and XOR. Carry is cleared for logic operations. Zero is calculated from the low four bits.



## Run from this folder

```sh
iverilog -g2012 -o alu_test alu.v tb.sv
vvp alu_test
```

## Verification

The [testbench](tb.sv) checks 1,024 input combinations against integer operations. HDL simulation is pending. A 15 + 1 test should assert both carry and zero.

## Lab exercise

Run the testbench with Icarus Verilog. Compare addition against the [ripple adder](../04-Digital-Electronics/README.md). Carry describes unsigned overflow. Signed overflow requires separate logic.
