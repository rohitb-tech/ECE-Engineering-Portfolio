[All labs](../README.md) · [Source code](Firmware/Firmware.ino) · [Full diagram](Circuit.svg)

# 07 · Ultrasonic Distance Measurement

**Arduino Uno R3** · Target build, simulation and hardware verification pending.

## Working principle

A 10 µs trigger launches a burst. Echo width measures round-trip time. At about 343 m/s, distance in cm equals microseconds × 0.0343 / 2.

## Hardware

Use one Arduino Uno R3 with suitable wiring and a breadboard where needed. HC-SR04 module. Power development boards via their standard USB connector where fitted.

![Ultrasonic Distance Measurement wiring](Circuit.svg)

## Pin connections

Each row is one path. Repeated node names are electrically common. Values marked k are in kilo-ohms.

| From | Connection | To |
|---|---|---|
| 5V | Direct | VCC |
| GND | Direct | GND |
| D7 | Direct | TRIG |
| D8 | Direct | ECHO |

## Build and upload

Open Firmware/Firmware.ino in Arduino IDE. Install and select Arduino AVR Boards → Arduino Uno. Connect via USB, select the board port, verify and upload. Open Serial Monitor at 9600 baud.

## Simulation

Add HC-SR04 to a Wokwi Uno. Click the sensor to vary distance. Create the circuit from the table, paste the sketch into the simulator and start it.

## Test procedure and expected behaviour

1. Set 100 cm and check for roughly 5.83 ms echo and 100 cm.
2. In simulation remove the echo connection and ground D8 to check No echo.

Record board revision, firmware version, stimulus, measured value, deviation and pass/fail for each run. Attach a trace or photo before reporting results.

## Viva questions

**Why divide by two?** The pulse travels out and back.

**Why set a timeout?** Missing echoes could block later readings.

[Uno R3](https://docs.arduino.cc/hardware/uno-rev3/)
