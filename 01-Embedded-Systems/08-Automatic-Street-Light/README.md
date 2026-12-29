[All labs](../README.md) · [Source code](Firmware/Firmware.ino) · [Full diagram](Circuit.svg)

# 08 · Automatic Street Light

**Arduino Uno R3** · Target build, simulation and hardware verification pending.

## Working principle

The upper LDR increases resistance in darkness, lowering A0. Separate turn-on and turn-off thresholds prevent chatter. The lamp is a demonstration LED.

## Hardware

Use one Arduino Uno R3 with suitable wiring and a breadboard where needed. LDR, 10 kΩ resistor, LED and 330 Ω resistor. Power development boards via their standard USB connector where fitted.

![Automatic Street Light wiring](Circuit.svg)

## Pin connections

Each row is one path. Repeated node names are electrically common. Values marked k are in kilo-ohms.

| From | Connection | To |
|---|---|---|
| 5V | LDR | A0 |
| A0 | 10k | GND |
| D6 | 330 ohm | LED anode |
| LED cathode | Direct | GND |

## Build and upload

Open Firmware/Firmware.ino in Arduino IDE. Install and select Arduino AVR Boards → Arduino Uno. Connect via USB, select the board port, verify and upload. Open Serial Monitor at 9600 baud.

## Simulation

Use Tinkercad with a photoresistor or substitute a pot across 5 V and ground with its wiper on A0. Create the circuit from the table, paste the sketch into the simulator and start it.

## Test procedure and expected behaviour

1. Sweep ADC readings through 300, 450, 600 and 450. Expect on, on, off and off.
2. Check that exactly 350 or 550 preserves the previous state.

Record board revision, firmware version, stimulus, measured value, deviation and pass/fail for each run. Attach a trace or photo before reporting results.

## Viva questions

**What is hysteresis?** Switching depends on the previous state inside a band.

**What if the divider is reversed?** The light response reverses.

[Uno R3](https://docs.arduino.cc/hardware/uno-rev3/)
