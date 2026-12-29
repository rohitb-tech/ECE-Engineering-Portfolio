[All labs](../README.md) · [Source code](main.c) · [Full diagram](Circuit.svg)

# 02 · Traffic Light Controller

**AT89S52 · 12 MHz** · Target build, simulation and hardware verification pending.

## Working principle

Three active-low masks select one lamp at a time. This classroom model covers one signal head only.

## Hardware

Use one AT89S52 · 12 MHz with suitable wiring and a breadboard where needed. Red, amber and green LEDs and three 2.2 kΩ resistors plus a regulated 5 V supply, AT89S52 programmer and the clock, reset and bypass parts shown below. Use a 40-pin DIP or a trainer with these circuits already fitted. Match crystal load capacitors to its datasheet. Power development boards via their standard USB connector where fitted.

![Traffic Light Controller wiring](Circuit.svg)

## Pin connections

Each row is one path. Repeated node names are electrically common. Values marked k are in kilo-ohms.

| From | Connection | To |
|---|---|---|
| P1.0 (1) | LED A via 2.2k to +5V | Red LED K |
| P1.1 (2) | LED A via 2.2k to +5V | Amber LED K |
| P1.2 (3) | LED A via 2.2k to +5V | Green LED K |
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

In Proteus VSM, place an AT89S52 or a classic 12-clock AT89C51 for these shared peripherals. Load the HEX into Program File, set 12 MHz and wire the diagram. Trace P1.0 through P1.2 for 20 seconds.

## Test procedure and expected behaviour

1. Time red for 4 s, green for 4 s and amber for 1.5 s in order.
2. Check that only one pin is low in every steady phase.

Record board revision, firmware version, stimulus, measured value, deviation and pass/fail for each run. Attach a trace or photo before reporting results.

## Viva questions

**Why write a byte?** One instruction can change all three latches.

**Why avoid this design in road equipment?** It lacks interlocks and fault monitoring.

[AT89S52 datasheet](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/doc1919.pdf)
