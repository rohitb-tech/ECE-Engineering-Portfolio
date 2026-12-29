[All labs](../README.md) · [Source code](Firmware/Firmware.ino) · [Full diagram](Circuit.svg)

# 12 · RTOS Multitasking System

**ESP32 DevKit V1 · WROOM-32** · Target build, simulation and hardware verification pending.

## Working principle

Two tasks use the same function with separate persistent channel parameters. Each blocks until its own next periodic wake time. GPIO uses 3.3 V logic.

## Hardware

Use one ESP32 DevKit V1 · WROOM-32 with suitable wiring and a breadboard where needed. Two LEDs and two 330 Ω resistors. Power development boards via their standard USB connector where fitted.

![RTOS Multitasking System wiring](Circuit.svg)

## Pin connections

Each row is one path. Repeated node names are electrically common. Values marked k are in kilo-ohms.

| From | Connection | To |
|---|---|---|
| GPIO25 | 330 ohm | Fast LED anode |
| GPIO26 | 330 ohm | Slow LED anode |
| GND | Direct | Both LED cathodes |

## Build and upload

Open Firmware/Firmware.ino in Arduino IDE. Install and select esp32 by Espressif Systems → ESP32 Dev Module (classic ESP32). Connect via USB, select the board port, verify and upload. Open Serial Monitor at 115200 baud.

## Simulation

Use Wokwi ESP32 DevKit V1. Add two LEDs and a logic analyser on GPIO25 and GPIO26. Create the circuit from the table, paste the sketch into the simulator and start it.

## Test procedure and expected behaviour

1. Capture 6 s and check periods near 0.5 s and 1.5 s.
2. Change the slow half-period to 500 ms and confirm only its period changes to 1 s.

Record board revision, firmware version, stimulus, measured value, deviation and pass/fail for each run. Attach a trace or photo before reporting results.

## Viva questions

**Why use delay-until?** Absolute wake targets limit accumulated drift.

**Why global parameters?** Both objects must survive setup returning.

[ESP32 Arduino core](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
