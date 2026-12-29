[All labs](../README.md) · [Source code](Firmware/Firmware.ino) · [Full diagram](Circuit.svg)

# 11 · Watchdog Timer System

**NUCLEO-F401RE** · Target build, simulation and hardware verification pending.

## Working principle

The independent watchdog uses its own oscillator. Healthy passes reload it every 250 ms. A lowercase x deliberately stops refreshing. A reset flag identifies the next boot.

## Hardware

Use one NUCLEO-F401RE with suitable wiring and a breadboard where needed. USB data cable and terminal. Power development boards via their standard USB connector where fitted.

![Watchdog Timer System wiring](Circuit.svg)

## Pin connections

Each row is one path. Repeated node names are electrically common. Values marked k are in kilo-ohms.

| From | Connection | To |
|---|---|---|
| PA2 / TX2 | On board | ST-LINK VCP RX |
| PA3 / RX2 | On board | ST-LINK VCP TX |
| ST-LINK USB | Power and serial | PC USB |
| PA5 | On-board resistor | LD2 |

## Build and upload

Open Firmware/Firmware.ino in Arduino IDE. Install and select STM32 MCU based boards → Nucleo-64 → Nucleo F401RE. Enable generic Serial using the default hardware U(S)ART, leave USB CDC disabled and select STM32CubeProgrammer via SWD. Connect via USB, select the board port, verify and upload. Open Serial Monitor at 115200 baud. Use the ST-LINK USB connector with factory VCP bridges. Close other terminals using that port. The STM32 core supplies the watchdog library.

## Simulation

Use an F401RE model with IWDG, LSI and reset flags plus a 115200 8N1 terminal on PA2/PA3. Disable debug freeze. Without watchdog emulation use the board for the reset test. Use the ELF from the Arduino build directory shown in verbose compilation output.

## Test procedure and expected behaviour

1. Watch LD2 for 10 s and check it toggles every 250 ms.
2. Send x once. Expect the LED to pause, Watchdog reset after roughly 2 s and blinking to resume.

Record board revision, firmware version, stimulus, measured value, deviation and pass/fail for each run. Attach a trace or photo before reporting results.

## Viva questions

**Why is timeout approximate?** The internal low-speed oscillator varies.

**Why avoid unconditional ISR refresh?** A hung foreground could be hidden.

[Nucleo board manual](https://www.st.com/resource/en/user_manual/dm00105823.pdf) · [STM32 core](https://github.com/stm32duino/Arduino_Core_STM32)
