"""Chạy giao diện Qt Designer với biểu đồ PyQtGraph và số liệu mô phỏng."""

import sys
import time
from bisect import bisect_left
from collections import deque
from datetime import datetime, timedelta, timezone
from math import ceil, floor, sin

from PySide6 import QtCore, QtGui, QtWidgets
import pyqtgraph as pg

from iot import Ui_NhaThongMinh


VN = timezone(timedelta(hours=7))
PERIOD = 2  # giây
WINDOWS = (300, 900, 3600)
ORANGE, BLUE = "#ff7928", "#168cef"


def number(value):
    return f"{value:.1f}".removesuffix(".0").replace(".", ",")


def demo(seconds, city):
    """Tạo 4 chuỗi mẫu độc lập, tính từ lúc mở cửa sổ. Không truy cập mạng."""
    t = seconds
    offset = (0, -4, -1, 0.5, -2, -9, -3, -1.5)[city]
    return (
        28.4 + 0.76 * sin(t / 165) + 0.24 * sin(t / 38) + 0.06 * sin(t / 7),
        72 + 2.6 * sin(t / 220) - 1.4 * sin(t / 54) + 0.3 * sin(t / 9),
        32 + offset + 1.1 * sin(t / 460) + 0.33 * sin(t / 83) + 0.07 * sin(t / 14),
        65 - offset + 3.2 * sin(t / 370) - 0.9 * sin(t / 66) + 0.3 * sin(t / 17),
    )


class HistoryPlot(pg.PlotWidget):
    """Dùng lại các đối tượng đồ thị khi nhận mẫu mới hoặc đổi bộ lọc."""

    def __init__(self, parent):
        super().__init__(parent=parent, background="white")
        self.setMinimumSize(0, 96)
        self.setMouseEnabled(x=False, y=False)
        self.setMenuEnabled(False)
        self.hideButtons()
        self.getViewBox().setDefaultPadding(0)
        self.getPlotItem().layout.setContentsMargins(0, 0, 0, 0)
        for name in ("left", "bottom"):
            axis = self.getAxis(name)
            axis.setPen(pg.mkPen("#dce6ee"))
            axis.setTextPen(pg.mkPen("#536983"))
            axis.setStyle(tickLength=0, tickFont=QtGui.QFont("Segoe UI", 9))
            axis.enableAutoSIPrefix(False)
        self.getAxis("left").setWidth(60)
        self.getAxis("left").setGrid(150)
        self.getAxis("left").setZValue(self.getViewBox().zValue() - 1)
        self.getAxis("bottom").setHeight(24)
        self.curve = self.plot(antialias=True)
        self.goal = pg.InfiniteLine(angle=0, pen=pg.mkPen(
            "#5c7491", width=1.8, style=QtCore.Qt.PenStyle.DashLine))
        self.goal.setZValue(3)
        self.addItem(self.goal)
        self.last = pg.ScatterPlotItem(size=10, pen=pg.mkPen("white", width=2))
        self.last.setZValue(4)
        self.addItem(self.last)
        self.guide = pg.InfiniteLine(angle=90, pen=pg.mkPen("#91a3b7"))
        self.tip = pg.TextItem(color="white", fill="#243953")
        for item in (self.guide, self.tip):
            item.setZValue(10)
            self.addItem(item, ignoreBounds=True)
            item.hide()
        self.color = None
        self.times = []
        self.scene().sigMouseMoved.connect(self.hover)

    def update_series(self, times, values, seconds, humidity, target):
        self.times, self.values = times, values
        self.unit = " %" if humidity else " °C"
        color = BLUE if humidity else ORANGE
        if color != self.color:
            self.color = color
            self.curve.setPen(pg.mkPen(color, width=2.6))
            self.last.setBrush(pg.mkBrush(color))
            gradient = QtGui.QLinearGradient(0, 1, 0, 0)
            gradient.setCoordinateMode(QtGui.QGradient.CoordinateMode.ObjectBoundingMode)
            tint = QtGui.QColor(color)
            tint.setAlpha(58)
            gradient.setColorAt(0, tint)
            tint.setAlpha(2)
            gradient.setColorAt(1, tint)
            self.curve.setFillBrush(QtGui.QBrush(gradient))

        self.goal.setVisible(target is not None)
        if target is not None:
            self.goal.setValue(target)
        bounds = values if target is None else values + [target]
        low, high = min(bounds), max(bounds)
        step = next((s for s in (0.5, 1, 2, 2.5, 5, 10, 15, 20, 25, 50)
                     if 3 * s >= high - low), 100)
        bottom = floor(low / step) * step
        top = max(bottom + 2 * step, ceil(high / step) * step)
        levels = [bottom + i * step for i in range(round((top - bottom) / step) + 1)]
        self.getAxis("left").setTicks([[(y, number(y) + self.unit) for y in levels]])
        self.top = top + 0.23 * step
        self.setYRange(bottom - 0.23 * step, self.top, padding=0)

        start, end = times[-1] - seconds, times[-1]
        fmt = "%H:%M" if seconds == 3600 else "%H:%M:%S"
        marks = [start + i * seconds / 4 for i in range(5)]
        self.getAxis("bottom").setTicks([[
            (x, datetime.fromtimestamp(x, VN).strftime(fmt)) for x in marks
        ]])
        pad = seconds * 0.055
        self.setXRange(start - pad, end + pad, padding=0)
        self.curve.setFillLevel(bottom - 0.23 * step)
        self.curve.setData(times, values)
        self.last.setData([end], [values[-1]])
        if self.underMouse():
            self.hover(self.mapToScene(self.mapFromGlobal(QtGui.QCursor.pos())))
        else:
            self.hide_tip()

    def hide_tip(self):
        self.tip.hide()
        self.guide.hide()

    def leaveEvent(self, event):
        self.hide_tip()
        super().leaveEvent(event)

    def hover(self, pos):
        view = self.getViewBox()
        if not self.times or not view.sceneBoundingRect().contains(pos):
            self.hide_tip()
            return
        x = view.mapSceneToView(pos).x()
        idx = min(bisect_left(self.times, x), len(self.times) - 1)
        if idx and abs(x - self.times[idx - 1]) < abs(x - self.times[idx]):
            idx -= 1
        stamp = self.times[idx]
        clock = datetime.fromtimestamp(stamp, VN).strftime("%H:%M:%S")
        self.guide.setValue(stamp)
        self.tip.setAnchor((int(stamp > sum(view.viewRange()[0]) / 2), 0))
        self.tip.setText(f" {clock}   {number(self.values[idx])}{self.unit} ")
        self.tip.setPos(stamp, self.top)
        self.guide.show()
        self.tip.show()


class Dashboard(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        # iot.py tự nạp ảnh và biểu tượng từ iot_rc.py.
        self.ui = Ui_NhaThongMinh()
        self.ui.setupUi(self)

        self.ui.plotHint.hide()
        self.chart = HistoryPlot(self.ui.plotLine)
        self.ui.plotLine.layout().addWidget(self.chart)
        self.origin = int(time.time())
        self.samples = deque()
        self.populate()

        # Kết nối các nút và bộ chọn của giao diện với hàm xử lý.
        ui = self.ui
        for button in (ui.indoorBtn, ui.outdoorBtn, ui.mainTemp, ui.mainHum):
            button.clicked.connect(self.draw)
        ui.mainRange.currentIndexChanged.connect(self.draw)
        ui.tempTarget.valueChanged.connect(self.draw)
        ui.humTarget.valueChanged.connect(self.draw)
        ui.chooseCity.currentIndexChanged.connect(self.populate)
        ui.refresh.clicked.connect(self.tick)

        self.timer = QtCore.QTimer(self)
        self.timer.setTimerType(QtCore.Qt.TimerType.PreciseTimer)
        self.timer.timeout.connect(self.tick)
        self.timer.start(PERIOD * 1000)

    def populate(self):
        # Nạp trước 1 giờ mô phỏng để xem được cả ba khoảng ngay khi mở.
        now = int(time.time())
        self.samples.clear()
        city = self.ui.chooseCity.currentIndex()
        for stamp in range(now - max(WINDOWS), now, PERIOD):
            self.samples.append((stamp, *demo(stamp - self.origin, city)))
        self.tick()

    def tick(self):
        now = int(time.time())
        self.record(now, *demo(now - self.origin, self.ui.chooseCity.currentIndex()))

    def record(self, stamp, temp, hum, outside_temp, outside_hum):
        """Điểm nhận số đo. Khi có cảm biến, thay nguồn mô phỏng gọi hàm này."""
        if self.samples and self.samples[-1][0] == stamp:
            self.samples.pop()
        self.samples.append((stamp, temp, hum, outside_temp, outside_hum))
        while self.samples[0][0] < stamp - max(WINDOWS):
            self.samples.popleft()
        ui = self.ui
        ui.tempReading.setText(number(temp) + " °C")
        ui.humReading.setText(number(hum) + " %")
        ui.outsideTemp.setText(number(outside_temp) + " °C")
        ui.outsideHum.setText("Độ ẩm " + number(outside_hum) + "%")
        dt = datetime.fromtimestamp(stamp, VN)
        day = ("Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ nhật")
        ui.today.setText(day[dt.weekday()] + dt.strftime(", %d/%m/%Y"))
        ui.timeVN.setText(dt.strftime("%H:%M"))
        ui.wxStamp.setText(dt.strftime("%H:%M  ·  %d/%m  (GMT+7)"))
        for i in range(5):
            getattr(ui, f"hour{i}").setText((dt + timedelta(hours=i + 1)).strftime("%H:00"))
        self.draw()

    def draw(self):
        ui = self.ui
        outdoor, humidity = ui.outdoorBtn.isChecked(), ui.mainHum.isChecked()
        seconds = WINDOWS[ui.mainRange.currentIndex()]
        column = 1 + int(humidity) + 2 * int(outdoor)
        cutoff = self.samples[-1][0] - seconds
        rows = [row for row in self.samples if row[0] >= cutoff]
        times = [row[0] for row in rows]
        values = [row[column] for row in rows]
        setting = ui.humTarget if humidity else ui.tempTarget
        self.chart.update_series(times, values, seconds, humidity, None if outdoor else setting.value())
        unit = self.chart.unit
        ui.mainColor.setStyleSheet(f"color:{self.chart.color};font-size:14px;font-weight:bold;")
        source = "Ngoài trời · " + ui.chooseCity.currentText() if outdoor else "Trong phòng"
        ui.mainLegendText.setText(source + " · Mô phỏng")
        ui.mainDash.setVisible(not outdoor)
        ui.mainDashLabel.setVisible(not outdoor)
        ui.mainDashLabel.setText(f"Mục tiêu {setting.value()}{unit}")
        ui.rangeSummary.setText(f"Thấp {number(min(values))}{unit}   ·   Cao {number(max(values))}{unit}")
        _, temp, hum, outside, _ = self.samples[-1]
        ui.welcomeHint.setText(
            f"Trong phòng {number(temp)} °C, ngoài trời {number(outside)} °C. "
            f"Độ ẩm trong phòng {number(hum)}%, mức đặt {ui.humTarget.value()}%."
        )


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    app.setStyle("Fusion")
    window = Dashboard()
    window.show()
    sys.exit(app.exec())
