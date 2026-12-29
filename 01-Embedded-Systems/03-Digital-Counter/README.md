[All labs](../README.md) · [Source code](main.c) · [Full diagram](Circuit.svg)

# 03 · Digital Counter

**AT89S52 · 12 MHz** · Target build, simulation and hardware verification pending.

## Working principle

The low nibble stores a number from zero through fifteen. Inverting it makes each lit lamp represent a set bit. Read P1.3 first.

## Hardware

Use one AT89S52 · 12 MHz with suitable wiring and a breadboard where needed. Four LEDs and four 2.2 kΩ resistors plus a regulated 5 V supply, AT89S52 programmer and the clock, reset and bypass parts shown below. Use a 40-pin DIP or a trainer with these circuits already fitted. Match crystal load capacitors to its datasheet. Power development boards via their standard USB connector where fitted.

![Digital Counter wiring](Circuit.svg)

## Pin connections

Each row is one path. Repeated node names are electrically common. Values marked k are in kilo-ohms.

| From | Connection | To |
|---|---|---|
| P1.0 (1) | LED A via 2.2k to +5V | Bit 0 LED K |
| P1.1 (2) | LED A via 2.2k to +5V | Bit 1 LED K |
| P1.2 (3) | LED A via 2.2k to +5V | Bit 2 LED K |
| P1.3 (4) | LED A via 2.2k to +5V | Bit 3 LED K |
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

In Proteus VSM, place an AT89S52 or a classic 12-clock AT89C51 for these shared peripherals. Load the HEX into Program File, set 12 MHz and wire the diagram. Capture the four pins for 17 seconds and invert the trace for positive logic.

## Test procedure and expected behaviour

1. Check that count 5 lights bits 2 and 0.
2. Check all four light at 15 and all go dark on the next tick.

Record board revision, firmware version, stimulus, measured value, deviation and pass/fail for each run. Attach a trace or photo before reporting results.

## Viva questions

**Why AND with 15?** It retains four bits.

**How often does bit 3 toggle?** Every eight increments.

[AT89S52 datasheet](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/doc1919.pdf)
