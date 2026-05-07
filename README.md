# ESP32 Mini Oscilloscope

A low-cost ESP32-based digital oscilloscope prototype with real-time waveform visualization on a laptop using Python.

---

## Project Overview

This project was inspired by the CircuitDigest ESP32 Mini Oscilloscope architecture and modified to use a laptop-based visualization system instead of the onboard OLED display.

The system captures analog signals using the ESP32 ADC and streams waveform data to a Python GUI through USB serial communication.

---

## Features

- Real-time waveform visualization
- ESP32 12-bit ADC acquisition
- Python-based oscilloscope GUI
- AC/DC coupling
- 1x/10x attenuation switching
- Analog front-end signal conditioning
- USB serial communication

---

## System Architecture

```text
Analog Signal
→ Analog Front-End
→ ESP32 ADC (GPIO33)
→ UART Serial Communication
→ Python GUI
→ Real-time Waveform Display
```

---

## Hardware Used

- ESP32 Development Board
- Resistors (100k, 10k)
- 0.1uF Capacitor
- Slide Switches
- Breadboard / Perfboard
- Jumper Wires
- USB Cable

---

## Software Used

- Arduino IDE
- Python
- pyqtgraph
- pyserial
- numpy

---

## Working Principle

The analog front-end conditions the incoming signal using attenuation and AC/DC coupling before feeding it into the ESP32 ADC.

The ESP32 continuously samples the analog voltage and transmits ADC data over UART serial communication.

A Python application receives the serial data, reconstructs waveform frames, and displays the signal in real time using pyqtgraph.

---

## Future Improvements

- Higher sampling rate using I2S + DMA
- Triggering system
- Voltage calibration
- PCB implementation
- FFT spectrum analysis
- Better noise filtering

---

## Learning Outcomes

This project provided practical exposure to:

- Embedded systems
- ADC sampling
- Analog front-end design
- Serial communication
- Real-time visualization
- Python instrumentation interfaces

---

## Author

Mayank Harsh
