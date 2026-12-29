[All labs](../README.md) · [Source code](Firmware/Firmware.ino) · [Full diagram](Circuit.svg)

# 06 · PWM Motor Speed Control

**Arduino Uno R3** · Target build, simulation and hardware verification pending.

## Working principle

Q1 switches the motor return. The diode stripe faces the external positive rail. Keep motor power separate from USB +5 V and join grounds. Start at minimum duty with the shaft secured and clear. Never drive a motor from GPIO.

## Hardware

Use one Arduino Uno R3 with suitable wiring and a breadboard where needed. 10 kΩ pot, IRLZ44N, 330 Ω, 10 kΩ, 1N5819, 100 µF (≥10 V), 5 V brushed motor with stall current below 0.5 A and separate current-limited 5 V supply. Power development boards via their standard USB connector where fitted.

![PWM Motor Speed Control wiring](Circuit.svg)

## Pin connections

Each row is one path. Repeated node names are electrically common. Values marked k are in kilo-ohms.

| From | Connection | To |
|---|---|---|
| 5V | Direct | Pot end 1 |
| A0 | Direct | Pot wiper |
| GND | Direct | Pot end 2 |
| D9 | 330 ohm | Q1 gate |
| Q1 gate | 10k pull-down | GND |
| Q1 source | Direct | GND |
| Q1 drain | Direct | Motor negative |
| Motor positive | Direct | External +5V |
| Q1 drain | 1N5819 A to K | External +5V |
| External GND | Direct | Uno GND |
| External +5V | 100 uF (+ at left) | External GND |

## Build and upload

Open Firmware/Firmware.ino in Arduino IDE. Install and select Arduino AVR Boards → Arduino Uno. Connect via USB, select the board port, verify and upload. Open Serial Monitor at 9600 baud.

## Simulation

Use a virtual Uno and scope on D9 with the pot connected. Omit the power stage for this logic check. Torque and transients require separate evaluation. Create the circuit from the table, paste the sketch into the simulator and start it.

## Test procedure and expected behaviour

1. With motor power off, check D9 at ADC 0, 512 and 1023 for codes 0, 128 and 255.
2. Verify diode polarity and pinout before applying motor power. Briefly increase duty and stop if the motor stalls.

Record board revision, firmware version, stimulus, measured value, deviation and pass/fail for each run. Attach a trace or photo before reporting results.

## Viva questions

**Why add the diode?** It carries inductive current at switch-off.

**Is RPM proportional to duty?** Load and friction affect speed.

[Uno R3](https://docs.arduino.cc/hardware/uno-rev3/)
