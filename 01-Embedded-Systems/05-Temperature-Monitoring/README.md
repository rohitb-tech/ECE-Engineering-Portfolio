[All labs](../README.md) · [Source code](Firmware/Firmware.ino) · [Full diagram](Circuit.svg)

# 05 · Temperature Monitoring

**Arduino Uno R3** · Target build, simulation and hardware verification pending.

## Working principle

With the flat face toward you and leads down, pins run 1 to 3 from left to right. Average 16 samples and subtract the 500 mV offset. The slope is 10 mV per °C. Adjust referenceV to the measured supply.

## Hardware

Use one Arduino Uno R3 with suitable wiring and a breadboard where needed. TMP36 in TO-92 and 100 nF bypass capacitor. Power development boards via their standard USB connector where fitted.

![Temperature Monitoring wiring](Circuit.svg)

## Pin connections

Each row is one path. Repeated node names are electrically common. Values marked k are in kilo-ohms.

| From | Connection | To |
|---|---|---|
| 5V | Direct | TMP36 +Vs (1) |
| A0 | Direct | TMP36 Vout (2) |
| GND | Direct | TMP36 GND (3) |
| TMP36 +Vs | 100 nF | GND |

## Build and upload

Open Firmware/Firmware.ino in Arduino IDE. Install and select Arduino AVR Boards → Arduino Uno. Connect via USB, select the board port, verify and upload. Open Serial Monitor at 9600 baud.

## Simulation

Use the TMP36 in Tinkercad Circuits or drive A0 from a simulated DC source in place of the sensor. Create the circuit from the table, paste the sketch into the simulator and start it.

## Test procedure and expected behaviour

1. Set 0.50 V and expect about 0 °C.
2. Set 0.75 V and expect 25 °C within about 1 °C in an ideal simulation.

Record board revision, firmware version, stimulus, measured value, deviation and pass/fail for each run. Attach a trace or photo before reporting results.

## Viva questions

**What is the nominal step?** About 0.49 °C per ADC count.

**Does averaging remove reference error?** No, it mainly reduces random noise.

[Uno R3](https://docs.arduino.cc/hardware/uno-rev3/)
