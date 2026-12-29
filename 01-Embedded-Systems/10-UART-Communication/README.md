[All labs](../README.md) · [Source code](Firmware/Firmware.ino) · [Full diagram](Circuit.svg)

# 10 · UART Communication

**NUCLEO-F401RE** · Target build, simulation and hardware verification pending.

## Working principle

The default USART2 passes bytes over the ST-LINK virtual COM port. The loop echoes each available byte unchanged.

## Hardware

Use one NUCLEO-F401RE with suitable wiring and a breadboard where needed. USB data cable and terminal. Power development boards via their standard USB connector where fitted.

![UART Communication wiring](Circuit.svg)

## Pin connections

Each row is one path. Repeated node names are electrically common. Values marked k are in kilo-ohms.

| From | Connection | To |
|---|---|---|
| PA2 / TX2 | On board | ST-LINK VCP RX |
| PA3 / RX2 | On board | ST-LINK VCP TX |
| ST-LINK USB | Power and serial | PC USB |

## Build and upload

Open Firmware/Firmware.ino in Arduino IDE. Install and select STM32 MCU based boards → Nucleo-64 → Nucleo F401RE. Enable generic Serial using the default hardware U(S)ART, leave USB CDC disabled and select STM32CubeProgrammer via SWD. Connect via USB, select the board port, verify and upload. Open Serial Monitor at 115200 baud. Use the ST-LINK USB connector with factory VCP bridges. Close other terminals using that port. The STM32 core supplies the watchdog library.

## Simulation

In a simulator with STM32F401RE USART2 support, load the exported ELF. Wire a virtual terminal RX to PA2 and TX to PA3 at 115200 8N1. Skip the USB bridge. Use the ELF from the Arduino build directory shown in verbose compilation output.

## Test procedure and expected behaviour

1. Disable local echo and line endings. Reset and look for UART ready.
2. Send ECE42 and expect exactly one ECE42 response.

Record board revision, firmware version, stimulus, measured value, deviation and pass/fail for each run. Attach a trace or photo before reporting results.

## Viva questions

**What is 8N1?** Eight data bits, no parity and one stop bit.

**What is the ideal byte rate?** 11520 bytes/s with ten bits per frame.

[Nucleo board manual](https://www.st.com/resource/en/user_manual/dm00105823.pdf) · [STM32 core](https://github.com/stm32duino/Arduino_Core_STM32)
