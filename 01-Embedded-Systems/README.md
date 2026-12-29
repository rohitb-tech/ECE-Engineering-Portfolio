# Embedded systems lab

Twelve independent firmware examples for the ECE Engineering Portfolio. Start with the LED timing lab or choose a board below. Each project includes a wiring diagram, build steps, test cases and viva answers.

**Verification status** · Target builds, circuit simulations and bench tests are pending. All outputs below are predictions.

| Lab | Target | Firmware |
|---|---|---|
| [01 · LED Blinking](01-LED-Blinking/README.md) | AT89S52 · 12 MHz | [Source](01-LED-Blinking/main.c) |
| [02 · Traffic Light Controller](02-Traffic-Light-Controller/README.md) | AT89S52 · 12 MHz | [Source](02-Traffic-Light-Controller/main.c) |
| [03 · Digital Counter](03-Digital-Counter/README.md) | AT89S52 · 12 MHz | [Source](03-Digital-Counter/main.c) |
| [04 · LCD Interfacing](04-LCD-Interfacing/README.md) | AT89S52 · 12 MHz | [Source](04-LCD-Interfacing/main.c) |
| [05 · Temperature Monitoring](05-Temperature-Monitoring/README.md) | Arduino Uno R3 | [Source](05-Temperature-Monitoring/Firmware/Firmware.ino) |
| [06 · PWM Motor Speed Control](06-PWM-Motor-Speed-Control/README.md) | Arduino Uno R3 | [Source](06-PWM-Motor-Speed-Control/Firmware/Firmware.ino) |
| [07 · Ultrasonic Distance Measurement](07-Ultrasonic-Distance-Measurement/README.md) | Arduino Uno R3 | [Source](07-Ultrasonic-Distance-Measurement/Firmware/Firmware.ino) |
| [08 · Automatic Street Light](08-Automatic-Street-Light/README.md) | Arduino Uno R3 | [Source](08-Automatic-Street-Light/Firmware/Firmware.ino) |
| [09 · Interrupt Based System](09-Interrupt-Based-System/README.md) | AT89S52 · 12 MHz | [Source](09-Interrupt-Based-System/main.c) |
| [10 · UART Communication](10-UART-Communication/README.md) | NUCLEO-F401RE | [Source](10-UART-Communication/Firmware/Firmware.ino) |
| [11 · Watchdog Timer System](11-Watchdog-Timer-System/README.md) | NUCLEO-F401RE | [Source](11-Watchdog-Timer-System/Firmware/Firmware.ino) |
| [12 · RTOS Multitasking System](12-RTOS-Multitasking-System/README.md) | ESP32 DevKit V1 · WROOM-32 | [Source](12-RTOS-Multitasking-System/Firmware/Firmware.ino) |

## Using the labs

Build one example at a time. Check component pinouts and disconnect power before rewiring. Record observations separately from predictions. The STM32 examples use the Arduino STM32 core. The 8051 examples use Keil C51.

[GitHub upload instructions](UPLOAD.md)
