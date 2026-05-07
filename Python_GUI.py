import serial
import numpy as np
import pyqtgraph as pg
from pyqtgraph.Qt import QtWidgets, QtCore

PORT = "COM8"
BAUD = 921600

ser = serial.Serial(PORT, BAUD, timeout=1)

app = QtWidgets.QApplication([])

win = pg.GraphicsLayoutWidget(show=True)
win.setWindowTitle("ESP32 Oscilloscope")

plot = win.addPlot()
plot.showGrid(x=True, y=True)

curve = plot.plot()

plot.setYRange(0, 4095)
plot.setXRange(0, 128)

def update():

    while ser.in_waiting > 260:

        b1 = ser.read(1)

        if b1 and b1[0] == 0xAA:

            b2 = ser.read(1)

            if b2 and b2[0] == 0x55:

                count_low = ser.read(1)[0]
                count_high = ser.read(1)[0]

                count = count_low | (count_high << 8)

                raw = ser.read(count * 2)

                if len(raw) == count * 2:

                    data = np.frombuffer(raw, dtype=np.uint16)

                    curve.setData(np.arange(len(data)), data)

timer = QtCore.QTimer()
timer.timeout.connect(update)
timer.start(100)

QtWidgets.QApplication.instance().exec()