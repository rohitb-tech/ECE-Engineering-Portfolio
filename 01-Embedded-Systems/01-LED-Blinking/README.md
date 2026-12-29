[All labs](../README.md) · [Source code](main.c) · [Full diagram](Circuit.svg)

# 01 · LED Blinking

**AT89S52 · 12 MHz** · Target build, simulation and hardware verification pending.

## Working principle

A low output sinks current. Timer 0 starts at 65536 − 1000 = 64536 (FC18 hex). Each tick takes 1 µs. Reload overhead slightly extends the delay.

## Hardware

Use one AT89S52 · 12 MHz with suitable wiring and a breadboard where needed. Red LED and 2.2 kΩ resistor plus a regulated 5 V supply, AT89S52 programmer and the clock, reset and bypass parts shown below. Use a 40-pin DIP or a trainer with these circuits already fitted. Match crystal load capacitors to its datasheet. Power development boards via their standard USB connector where fitted.

![LED Blinking wiring](Circuit.svg)

## Pin connections

Each row is one path. Repeated node names are electrically common. Values marked k are in kilo-ohms.

| From | Connection | To |
|---|---|---|
| P1.0 (1) | LED A via 2.2k to +5V | Red LED K |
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

In Proteus VSM, place an AT89S52 or a classic 12-clock AT89C51 for these shared peripherals. Load the HEX into Program File, set 12 MHz and wire the diagram. Probe P1.0 with a logic analyser.

## Test procedure and expected behaviour

1. Measure five periods. Expect roughly 5 s total.
2. Change both delays to 250 ms and check for roughly twice the frequency.

Record board revision, firmware version, stimulus, measured value, deviation and pass/fail for each run. Attach a trace or photo before reporting results.

## Viva questions

**Why invert the LED logic?** The anode is fed from +5 V.

**What changes at 6 MHz?** Each timer tick takes twice as long.

[AT89S52 datasheet](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/doc1919.pdf)
