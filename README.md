# ECE Engineering Portfolio

**Rohit Bhattacharya** · Electronics and Communication Engineering

## Start here

[12 embedded systems labs](01-Embedded-Systems/README.md) cover 8051 timing and interrupts, Arduino sensing and PWM, STM32 serial communication and watchdog recovery, and ESP32 task scheduling. Each includes firmware, wiring, a test plan and viva questions. Target verification is pending.

For a quick software demonstration, run `python run_labs.py` from the repository root with Python 3.10 or newer. The [verification guide](13-Technical-Documentation/README.md) explains the eight checks and their limits.

## Engineering projects

| Domain | Project |
|---|---|
| IoT Projects | [HTTP temperature gateway](02-IoT-Projects/README.md) |
| VLSI and Verilog | [Four-bit ALU](03-VLSI-and-Verilog/README.md) |
| Digital Electronics | [Ripple-carry adder](04-Digital-Electronics/README.md) |
| Analog Electronics | [RC low-pass response](05-Analog-Electronics/README.md) |
| PCB and Hardware Design | [RC filter board planning](06-PCB-and-Hardware-Design/README.md) |
| Digital Signal Processing | [Two-tap FIR noise rejection](07-Digital-Signal-Processing/README.md) |
| Digital Image Processing | [Impulse noise removal](08-Digital-Image-Processing/README.md) |
| Wireless Communication | [BPSK error rate in AWGN](09-Wireless-Communication/README.md) |
| Robotics and Automation | [Line-following controller](10-Robotics-and-Automation/README.md) |

## Results from reproducible examples

![Noisy edge, mean filter and median filter](08-Digital-Image-Processing/comparison.png)

*Left to right — noisy input, mean filter, median filter.*

- **Signal processing** · A two-sample average reduced RMS error from 0.40000 to 0.05534 on a synthetic noisy sine.
- **Image processing** · Median filtering reduced mean absolute error from 15.287 to 0.962 on a synthetic step edge.
- **Wireless communication** · The simulated BPSK bit error rate fell from 0.07776 at 0 dB to 0.00238 at 6 dB.

[Run log](13-Technical-Documentation/results.txt) · [Lab record](13-Technical-Documentation/lab-record.md) · [Smart India Hackathon](11-Smart-India-Hackathon/README.md) · [Certifications](12-Certifications/README.md)
