[Portfolio](../README.md)

# Technical documentation

[Software run log](results.txt) · [Lab record template](lab-record.md) · [Run script](../run_labs.py)

## Reproduce the checks

From the repository root run `python run_labs.py` with Python 3.10 or newer and assertions enabled. No third-party packages are required. The IoT check needs a local loopback socket. The DSP and image examples regenerate samples.csv, three PGM images and comparison.png in their project folders.

The runner stops on the first failure. The saved log records one Python 3.12 run. Numerical results can vary with the interpreter. The eight checks cover HTTP behaviour, arithmetic, the analytic filter response, the net table, FIR filtering, image filtering, BPSK and robot command logic.

## Separate verification

| Area | Remaining evidence |
|---|---|
| Embedded systems | Target builds, simulation traces and hardware measurements |
| Verilog | Icarus testbench output and synthesis report |
| Analog | SPICE sweep and measured response |
| PCB | CAD layout, rule checks and continuity readings |
| Robotics and IoT | Device integration and physical trials |
