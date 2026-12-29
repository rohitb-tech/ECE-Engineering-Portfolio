[All labs](../README.md) · [Source code](main.c) · [Full diagram](Circuit.svg)

# 04 · LCD Interfacing

**AT89S52 · 12 MHz** · Target build, simulation and hardware verification pending.

## Working principle

The LCD latches eight bits on the falling enable edge. RS selects command or character data. Three 30h writes establish 8-bit mode. Leave the optional backlight disconnected.

## Hardware

Use one AT89S52 · 12 MHz with suitable wiring and a breadboard where needed. HD44780-compatible 5 V 16×2 LCD and 10 kΩ contrast potentiometer plus a regulated 5 V supply, AT89S52 programmer and the clock, reset and bypass parts shown below. Use a 40-pin DIP or a trainer with these circuits already fitted. Match crystal load capacitors to its datasheet. Power development boards via their standard USB connector where fitted.

![LCD Interfacing wiring](Circuit.svg)

## Pin connections

Each row is one path. Repeated node names are electrically common. Values marked k are in kilo-ohms.

| From | Connection | To |
|---|---|---|
| GND | Direct | LCD VSS (1) and RW (5) |
| +5V | Direct | LCD VDD (2) |
| Pot wiper | Ends to +5V and GND | LCD VO (3) |
| P3.0 (10) | Direct | LCD RS (4) |
| P3.1 (11) | Direct | LCD E (6) |
| P2.0 (21) | Direct | LCD D0 (7) |
| P2.1 (22) | Direct | LCD D1 (8) |
| P2.2 (23) | Direct | LCD D2 (9) |
| P2.3 (24) | Direct | LCD D3 (10) |
| P2.4 (25) | Direct | LCD D4 (11) |
| P2.5 (26) | Direct | LCD D5 (12) |
| P2.6 (27) | Direct | LCD D6 (13) |
| P2.7 (28) | Direct | LCD D7 (14) |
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

In Proteus VSM, place an AT89S52 or a classic 12-clock AT89C51 for these shared peripherals. Load the HEX into Program File, set 12 MHz and wire the diagram. Use an LM016L display model. Inspect RS and E during initialization.

## Test procedure and expected behaviour

1. Reset and adjust contrast until ECE LAB appears at row 1 column 1.
2. Change the string to HELLO, rebuild and check the new text.

Record board revision, firmware version, stimulus, measured value, deviation and pass/fail for each run. Attach a trace or photo before reporting results.

## Viva questions

**Why ground RW?** This driver only writes.

**Why delay after clear?** Clearing display RAM needs extra time.

[AT89S52 datasheet](https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/doc1919.pdf)
