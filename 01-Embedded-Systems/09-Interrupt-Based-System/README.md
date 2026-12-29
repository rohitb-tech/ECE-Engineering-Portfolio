[All labs](../README.md) · [Source code](main.c) · [Full diagram](Circuit.svg)

# 09 · Interrupt Based System

**AT89S52 · 12 MHz** · Target build, simulation and hardware verification pending.

## Working principle

INT0 detects a falling edge. The ISR masks further edges and flags work. The foreground validates the press and waits for release before rearming.

## Hardware

Use one AT89S52 · 12 MHz with suitable wiring and a breadboard where needed. Pushbutton, 10 kΩ pull-up, LED and 2.2 kΩ resistor plus a regulated 5 V supply, AT89S52 programmer and the clock, reset and bypass parts shown below. Use a 40-pin DIP or a trainer with these circuits already fitted. Match crystal load capacitors to its datasheet. Power development boards via their standard USB connector where fitted.

![Interrupt Based System wiring](Circuit.svg)

## Pin connections

Each row is one path. Repeated node names are electrically common. Values marked k are in kilo-ohms.

| From | Connection | To |
|---|---|---|
| P1.0 (1) | LED A via 2.2k to +5V | Red LED K |
| P3.2 (12) | Normally open button | GND |
| P3.2 (12) | 10k | +5V |
| VCC (40), EA (31) | Direct | +5V |
| GND (20) | Direct | GND |
| VCC (40) | 100 nF bypass | GND |
| XTAL1 (19) | 12 MHz crystal | XTAL2 (18) |
| XTAL1 (19) | 22 pF | GND |
| XTAL2 (18) | 22 pF | GND |
| RST (9) | 10k | GND |
| +5V | 10 uF (+ at left) | RST (9) |

## Build and upload

Create a Keil µVision C51 project for AT89S52. Add main.c, select 12 MHz and enable Create HEX File under Output. Build and flash the HEX with a compatible programmer. Disconnect the programmer before standalone testing.

## Simulation

In Proteus VSM, place an AT89S52 or a classic 12-clock AT89C51 for these shared peripherals. Load the HEX into Program File, set 12 MHz and wire the diagram. Connect an interactive pushbutton and monitor INT0 and P1.0.

## Test procedure and expected behaviour

1. Hold the button for 2 s and expect one toggle.
2. Release for 100 ms and press again to restore the initial state. Try a 5 ms pulse and expect rejection.

Record board revision, firmware version, stimulus, measured value, deviation and pass/fail for each run. Attach a trace or photo before reporting results.

## Viva questions

**Why volatile?** An interrupt can modify the flag asynchronously.

**What is lost while masked?** Additional brief presses may be missed.

[AT89S52 datasheet](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/doc1919.pdf)
