# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'iot.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractSpinBox, QApplication, QCheckBox, QComboBox,
    QFrame, QGridLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSlider,
    QSpacerItem, QSpinBox, QStackedWidget, QTextBrowser,
    QVBoxLayout, QWidget)
import iot_rc

class Ui_NhaThongMinh(object):
    def setupUi(self, NhaThongMinh):
        if not NhaThongMinh.objectName():
            NhaThongMinh.setObjectName(u"NhaThongMinh")
        NhaThongMinh.resize(1360, 850)
        icon = QIcon()
        icon.addFile(u":/assets/hcm_ute.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        NhaThongMinh.setWindowIcon(icon)
        self.layout_NhaThongMinh = QVBoxLayout(NhaThongMinh)
        self.layout_NhaThongMinh.setSpacing(0)
        self.layout_NhaThongMinh.setObjectName(u"layout_NhaThongMinh")
        self.layout_NhaThongMinh.setContentsMargins(0, 0, 0, 0)
        self.topBar = QFrame(NhaThongMinh)
        self.topBar.setObjectName(u"topBar")
        self.topBar.setMinimumSize(QSize(0, 80))
        self.topBar.setMaximumSize(QSize(16777215, 80))
        self.layout_topBar = QHBoxLayout(self.topBar)
        self.layout_topBar.setSpacing(12)
        self.layout_topBar.setObjectName(u"layout_topBar")
        self.layout_topBar.setContentsMargins(20, 4, 24, 4)
        self.schoolLogo = QLabel(self.topBar)
        self.schoolLogo.setObjectName(u"schoolLogo")
        self.schoolLogo.setScaledContents(True)
        self.schoolLogo.setMinimumSize(QSize(59, 70))
        self.schoolLogo.setMaximumSize(QSize(59, 70))
        self.schoolLogo.setPixmap(QPixmap(u":/assets/hcm_ute.png"))

        self.layout_topBar.addWidget(self.schoolLogo)

        self.sep = QFrame(self.topBar)
        self.sep.setObjectName(u"sep")
        self.sep.setMinimumSize(QSize(1, 28))
        self.sep.setMaximumSize(QSize(1, 28))

        self.layout_topBar.addWidget(self.sep)

        self.roomName = QLineEdit(self.topBar)
        self.roomName.setObjectName(u"roomName")
        self.roomName.setMinimumSize(QSize(0, 40))
        self.roomName.setMaximumSize(QSize(162, 40))
        self.roomName.setMaxLength(24)

        self.layout_topBar.addWidget(self.roomName)

        self.previewTag = QLabel(self.topBar)
        self.previewTag.setObjectName(u"previewTag")
        self.previewTag.setMinimumSize(QSize(0, 26))
        self.previewTag.setMaximumSize(QSize(16777215, 26))

        self.layout_topBar.addWidget(self.previewTag)

        self.pad0 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_topBar.addItem(self.pad0)

        self.today = QLabel(self.topBar)
        self.today.setObjectName(u"today")

        self.layout_topBar.addWidget(self.today)

        self.timeVN = QLabel(self.topBar)
        self.timeVN.setObjectName(u"timeVN")
        self.timeVN.setMaximumSize(QSize(16777215, 40))

        self.layout_topBar.addWidget(self.timeVN)


        self.layout_NhaThongMinh.addWidget(self.topBar)

        self.body = QFrame(NhaThongMinh)
        self.body.setObjectName(u"body")
        self.layout_body = QVBoxLayout(self.body)
        self.layout_body.setSpacing(0)
        self.layout_body.setObjectName(u"layout_body")
        self.layout_body.setContentsMargins(19, 12, 19, 12)
        self.overview = QWidget(self.body)
        self.overview.setObjectName(u"overview")
        self.dashboardGrid = QGridLayout(self.overview)
        self.dashboardGrid.setObjectName(u"dashboardGrid")
        self.dashboardGrid.setHorizontalSpacing(16)
        self.dashboardGrid.setVerticalSpacing(12)
        self.dashboardGrid.setContentsMargins(0, 0, 0, 0)
        self.climate = QFrame(self.overview)
        self.climate.setObjectName(u"climate")
        self.layout_climate = QHBoxLayout(self.climate)
        self.layout_climate.setSpacing(14)
        self.layout_climate.setObjectName(u"layout_climate")
        self.layout_climate.setContentsMargins(0, 0, 0, 0)
        self.roomArt = QFrame(self.climate)
        self.roomArt.setObjectName(u"roomArt")
        self.roomArt.setMinimumSize(QSize(265, 168))

        self.layout_climate.addWidget(self.roomArt)

        self.indoor = QFrame(self.climate)
        self.indoor.setObjectName(u"indoor")
        self.layout_indoor = QVBoxLayout(self.indoor)
        self.layout_indoor.setSpacing(12)
        self.layout_indoor.setObjectName(u"layout_indoor")
        self.layout_indoor.setContentsMargins(0, 0, 0, 0)
        self.tempBox = QFrame(self.indoor)
        self.tempBox.setObjectName(u"tempBox")
        self.tempBox.setMinimumSize(QSize(0, 119))
        self.layout_tempBox = QVBoxLayout(self.tempBox)
        self.layout_tempBox.setSpacing(1)
        self.layout_tempBox.setObjectName(u"layout_tempBox")
        self.layout_tempBox.setContentsMargins(12, 7, 12, 7)
        self.tempTitleRow = QFrame(self.tempBox)
        self.tempTitleRow.setObjectName(u"tempTitleRow")
        self.layout_tempTitleRow = QHBoxLayout(self.tempTitleRow)
        self.layout_tempTitleRow.setSpacing(7)
        self.layout_tempTitleRow.setObjectName(u"layout_tempTitleRow")
        self.layout_tempTitleRow.setContentsMargins(0, 0, 0, 0)
        self.tempIcon = QLabel(self.tempTitleRow)
        self.tempIcon.setObjectName(u"tempIcon")
        self.tempIcon.setMinimumSize(QSize(24, 24))
        self.tempIcon.setMaximumSize(QSize(24, 24))

        self.layout_tempTitleRow.addWidget(self.tempIcon)

        self.tempTitle = QLabel(self.tempTitleRow)
        self.tempTitle.setObjectName(u"tempTitle")

        self.layout_tempTitleRow.addWidget(self.tempTitle)

        self.pad1 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_tempTitleRow.addItem(self.pad1)

        self.tempMode = QComboBox(self.tempTitleRow)
        self.tempMode.addItem("")
        self.tempMode.addItem("")
        self.tempMode.setObjectName(u"tempMode")
        self.tempMode.setMinimumSize(QSize(102, 26))
        self.tempMode.setMaximumSize(QSize(102, 26))
        self.tempMode.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_tempTitleRow.addWidget(self.tempMode)


        self.layout_tempBox.addWidget(self.tempTitleRow)

        self.tempReadRow = QFrame(self.tempBox)
        self.tempReadRow.setObjectName(u"tempReadRow")
        self.layout_tempReadRow = QHBoxLayout(self.tempReadRow)
        self.layout_tempReadRow.setSpacing(6)
        self.layout_tempReadRow.setObjectName(u"layout_tempReadRow")
        self.layout_tempReadRow.setContentsMargins(0, 0, 0, 0)
        self.tempReading = QLabel(self.tempReadRow)
        self.tempReading.setObjectName(u"tempReading")

        self.layout_tempReadRow.addWidget(self.tempReading)

        self.pad2 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_tempReadRow.addItem(self.pad2)

        self.tempTarget = QSpinBox(self.tempReadRow)
        self.tempTarget.setObjectName(u"tempTarget")
        self.tempTarget.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.tempTarget.setAlignment(Qt.AlignRight|Qt.AlignVCenter)
        self.tempTarget.setMinimumSize(QSize(86, 24))
        self.tempTarget.setMinimum(18)
        self.tempTarget.setMaximum(32)
        self.tempTarget.setValue(26)

        self.layout_tempReadRow.addWidget(self.tempTarget)


        self.layout_tempBox.addWidget(self.tempReadRow)

        self.tempSlider = QSlider(self.tempBox)
        self.tempSlider.setObjectName(u"tempSlider")
        self.tempSlider.setMinimumSize(QSize(0, 21))
        self.tempSlider.setMaximumSize(QSize(16777215, 21))
        self.tempSlider.setOrientation(Qt.Horizontal)
        self.tempSlider.setMinimum(18)
        self.tempSlider.setMaximum(32)
        self.tempSlider.setValue(26)
        self.tempSlider.setPageStep(1)

        self.layout_tempBox.addWidget(self.tempSlider)

        self.tempState = QLabel(self.tempBox)
        self.tempState.setObjectName(u"tempState")

        self.layout_tempBox.addWidget(self.tempState)


        self.layout_indoor.addWidget(self.tempBox)

        self.humBox = QFrame(self.indoor)
        self.humBox.setObjectName(u"humBox")
        self.humBox.setMinimumSize(QSize(0, 119))
        self.layout_humBox = QVBoxLayout(self.humBox)
        self.layout_humBox.setSpacing(1)
        self.layout_humBox.setObjectName(u"layout_humBox")
        self.layout_humBox.setContentsMargins(12, 7, 12, 7)
        self.humTitleRow = QFrame(self.humBox)
        self.humTitleRow.setObjectName(u"humTitleRow")
        self.layout_humTitleRow = QHBoxLayout(self.humTitleRow)
        self.layout_humTitleRow.setSpacing(7)
        self.layout_humTitleRow.setObjectName(u"layout_humTitleRow")
        self.layout_humTitleRow.setContentsMargins(0, 0, 0, 0)
        self.humIcon = QLabel(self.humTitleRow)
        self.humIcon.setObjectName(u"humIcon")
        self.humIcon.setMinimumSize(QSize(24, 24))
        self.humIcon.setMaximumSize(QSize(24, 24))

        self.layout_humTitleRow.addWidget(self.humIcon)

        self.humTitle = QLabel(self.humTitleRow)
        self.humTitle.setObjectName(u"humTitle")

        self.layout_humTitleRow.addWidget(self.humTitle)

        self.pad3 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_humTitleRow.addItem(self.pad3)

        self.humMode = QComboBox(self.humTitleRow)
        self.humMode.addItem("")
        self.humMode.addItem("")
        self.humMode.setObjectName(u"humMode")
        self.humMode.setMinimumSize(QSize(102, 26))
        self.humMode.setMaximumSize(QSize(102, 26))
        self.humMode.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_humTitleRow.addWidget(self.humMode)


        self.layout_humBox.addWidget(self.humTitleRow)

        self.humReadRow = QFrame(self.humBox)
        self.humReadRow.setObjectName(u"humReadRow")
        self.layout_humReadRow = QHBoxLayout(self.humReadRow)
        self.layout_humReadRow.setSpacing(6)
        self.layout_humReadRow.setObjectName(u"layout_humReadRow")
        self.layout_humReadRow.setContentsMargins(0, 0, 0, 0)
        self.humReading = QLabel(self.humReadRow)
        self.humReading.setObjectName(u"humReading")

        self.layout_humReadRow.addWidget(self.humReading)

        self.pad4 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_humReadRow.addItem(self.pad4)

        self.humTarget = QSpinBox(self.humReadRow)
        self.humTarget.setObjectName(u"humTarget")
        self.humTarget.setButtonSymbols(QAbstractSpinBox.NoButtons)
        self.humTarget.setAlignment(Qt.AlignRight|Qt.AlignVCenter)
        self.humTarget.setMinimumSize(QSize(86, 24))
        self.humTarget.setMinimum(35)
        self.humTarget.setMaximum(80)
        self.humTarget.setValue(60)

        self.layout_humReadRow.addWidget(self.humTarget)


        self.layout_humBox.addWidget(self.humReadRow)

        self.humSlider = QSlider(self.humBox)
        self.humSlider.setObjectName(u"humSlider")
        self.humSlider.setMinimumSize(QSize(0, 21))
        self.humSlider.setMaximumSize(QSize(16777215, 21))
        self.humSlider.setOrientation(Qt.Horizontal)
        self.humSlider.setMinimum(35)
        self.humSlider.setMaximum(80)
        self.humSlider.setValue(60)
        self.humSlider.setPageStep(1)

        self.layout_humBox.addWidget(self.humSlider)

        self.humState = QLabel(self.humBox)
        self.humState.setObjectName(u"humState")

        self.layout_humBox.addWidget(self.humState)


        self.layout_indoor.addWidget(self.humBox)

        self.layout_indoor.setStretch(0, 1)
        self.layout_indoor.setStretch(1, 1)

        self.layout_climate.addWidget(self.indoor)

        self.layout_climate.setStretch(0, 187)
        self.layout_climate.setStretch(1, 100)

        self.dashboardGrid.addWidget(self.climate, 0, 0, 1, 1)

        self.outdoor = QFrame(self.overview)
        self.outdoor.setObjectName(u"outdoor")
        self.layout_outdoor = QVBoxLayout(self.outdoor)
        self.layout_outdoor.setSpacing(3)
        self.layout_outdoor.setObjectName(u"layout_outdoor")
        self.layout_outdoor.setContentsMargins(18, 10, 18, 10)
        self.location = QFrame(self.outdoor)
        self.location.setObjectName(u"location")
        self.layout_location = QHBoxLayout(self.location)
        self.layout_location.setSpacing(6)
        self.layout_location.setObjectName(u"layout_location")
        self.layout_location.setContentsMargins(0, 0, 0, 0)
        self.locationIcon = QLabel(self.location)
        self.locationIcon.setObjectName(u"locationIcon")
        self.locationIcon.setMinimumSize(QSize(21, 21))
        self.locationIcon.setMaximumSize(QSize(21, 21))

        self.layout_location.addWidget(self.locationIcon)

        self.chooseCity = QComboBox(self.location)
        self.chooseCity.addItem("")
        self.chooseCity.addItem("")
        self.chooseCity.addItem("")
        self.chooseCity.addItem("")
        self.chooseCity.addItem("")
        self.chooseCity.addItem("")
        self.chooseCity.addItem("")
        self.chooseCity.addItem("")
        self.chooseCity.setObjectName(u"chooseCity")
        self.chooseCity.setMinimumSize(QSize(0, 36))
        self.chooseCity.setMaximumSize(QSize(16777215, 36))

        self.layout_location.addWidget(self.chooseCity)

        self.where = QLabel(self.location)
        self.where.setObjectName(u"where")

        self.layout_location.addWidget(self.where)

        self.pad5 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_location.addItem(self.pad5)

        self.refresh = QPushButton(self.location)
        self.refresh.setObjectName(u"refresh")
        icon1 = QIcon()
        icon1.addFile(u":/assets/reload.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.refresh.setIcon(icon1)
        self.refresh.setIconSize(QSize(21, 21))
        self.refresh.setMinimumSize(QSize(32, 30))
        self.refresh.setMaximumSize(QSize(32, 30))
        self.refresh.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_location.addWidget(self.refresh)


        self.layout_outdoor.addWidget(self.location)

        self.weatherViews = QStackedWidget(self.outdoor)
        self.weatherViews.setObjectName(u"weatherViews")
        self.forecast = QWidget()
        self.forecast.setObjectName(u"forecast")
        self.layout_forecast = QVBoxLayout(self.forecast)
        self.layout_forecast.setSpacing(3)
        self.layout_forecast.setObjectName(u"layout_forecast")
        self.layout_forecast.setContentsMargins(0, 0, 0, 0)
        self.current = QFrame(self.forecast)
        self.current.setObjectName(u"current")
        self.layout_current = QHBoxLayout(self.current)
        self.layout_current.setSpacing(10)
        self.layout_current.setObjectName(u"layout_current")
        self.layout_current.setContentsMargins(0, 0, 0, 0)
        self.conditionIcon = QLabel(self.current)
        self.conditionIcon.setObjectName(u"conditionIcon")
        self.conditionIcon.setMinimumSize(QSize(56, 56))
        self.conditionIcon.setMaximumSize(QSize(56, 56))

        self.layout_current.addWidget(self.conditionIcon)

        self.outsideTemp = QLabel(self.current)
        self.outsideTemp.setObjectName(u"outsideTemp")

        self.layout_current.addWidget(self.outsideTemp)

        self.pad6 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_current.addItem(self.pad6)

        self.conditionInfo = QFrame(self.current)
        self.conditionInfo.setObjectName(u"conditionInfo")
        self.layout_conditionInfo = QVBoxLayout(self.conditionInfo)
        self.layout_conditionInfo.setSpacing(3)
        self.layout_conditionInfo.setObjectName(u"layout_conditionInfo")
        self.layout_conditionInfo.setContentsMargins(0, 0, 0, 0)
        self.pad7 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_conditionInfo.addItem(self.pad7)

        self.condition = QLabel(self.conditionInfo)
        self.condition.setObjectName(u"condition")

        self.layout_conditionInfo.addWidget(self.condition)

        self.outsideHum = QLabel(self.conditionInfo)
        self.outsideHum.setObjectName(u"outsideHum")

        self.layout_conditionInfo.addWidget(self.outsideHum)

        self.pad8 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_conditionInfo.addItem(self.pad8)


        self.layout_current.addWidget(self.conditionInfo)


        self.layout_forecast.addWidget(self.current)

        self.hourlyRule = QFrame(self.forecast)
        self.hourlyRule.setObjectName(u"hourlyRule")
        self.hourlyRule.setMinimumSize(QSize(0, 1))
        self.hourlyRule.setMaximumSize(QSize(16777215, 1))

        self.layout_forecast.addWidget(self.hourlyRule)

        self.hourlyRow = QFrame(self.forecast)
        self.hourlyRow.setObjectName(u"hourlyRow")
        self.layout_hourlyRow = QHBoxLayout(self.hourlyRow)
        self.layout_hourlyRow.setSpacing(3)
        self.layout_hourlyRow.setObjectName(u"layout_hourlyRow")
        self.layout_hourlyRow.setContentsMargins(0, 0, 0, 0)
        self.hourCell0 = QFrame(self.hourlyRow)
        self.hourCell0.setObjectName(u"hourCell0")
        self.layout_hourCell0 = QVBoxLayout(self.hourCell0)
        self.layout_hourCell0.setSpacing(0)
        self.layout_hourCell0.setObjectName(u"layout_hourCell0")
        self.layout_hourCell0.setContentsMargins(0, 0, 0, 0)
        self.hour0 = QLabel(self.hourCell0)
        self.hour0.setObjectName(u"hour0")
        self.hour0.setAlignment(Qt.AlignCenter)

        self.layout_hourCell0.addWidget(self.hour0)

        self.illustration0 = QFrame(self.hourCell0)
        self.illustration0.setObjectName(u"illustration0")
        self.illustration0.setMaximumSize(QSize(16777215, 28))
        self.illustration0.setMinimumSize(QSize(0, 28))
        self.layout_illustration0 = QHBoxLayout(self.illustration0)
        self.layout_illustration0.setSpacing(0)
        self.layout_illustration0.setObjectName(u"layout_illustration0")
        self.layout_illustration0.setContentsMargins(0, 0, 0, 0)
        self.pad9 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_illustration0.addItem(self.pad9)

        self.symbol0 = QLabel(self.illustration0)
        self.symbol0.setObjectName(u"symbol0")
        self.symbol0.setMinimumSize(QSize(28, 28))
        self.symbol0.setMaximumSize(QSize(28, 28))

        self.layout_illustration0.addWidget(self.symbol0)

        self.pad10 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_illustration0.addItem(self.pad10)


        self.layout_hourCell0.addWidget(self.illustration0)

        self.degree0 = QLabel(self.hourCell0)
        self.degree0.setObjectName(u"degree0")
        self.degree0.setAlignment(Qt.AlignCenter)

        self.layout_hourCell0.addWidget(self.degree0)

        self.rain0 = QLabel(self.hourCell0)
        self.rain0.setObjectName(u"rain0")
        self.rain0.setAlignment(Qt.AlignCenter)

        self.layout_hourCell0.addWidget(self.rain0)


        self.layout_hourlyRow.addWidget(self.hourCell0)

        self.hourCell1 = QFrame(self.hourlyRow)
        self.hourCell1.setObjectName(u"hourCell1")
        self.layout_hourCell1 = QVBoxLayout(self.hourCell1)
        self.layout_hourCell1.setSpacing(0)
        self.layout_hourCell1.setObjectName(u"layout_hourCell1")
        self.layout_hourCell1.setContentsMargins(0, 0, 0, 0)
        self.hour1 = QLabel(self.hourCell1)
        self.hour1.setObjectName(u"hour1")
        self.hour1.setAlignment(Qt.AlignCenter)

        self.layout_hourCell1.addWidget(self.hour1)

        self.illustration1 = QFrame(self.hourCell1)
        self.illustration1.setObjectName(u"illustration1")
        self.illustration1.setMaximumSize(QSize(16777215, 28))
        self.illustration1.setMinimumSize(QSize(0, 28))
        self.layout_illustration1 = QHBoxLayout(self.illustration1)
        self.layout_illustration1.setSpacing(0)
        self.layout_illustration1.setObjectName(u"layout_illustration1")
        self.layout_illustration1.setContentsMargins(0, 0, 0, 0)
        self.pad11 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_illustration1.addItem(self.pad11)

        self.symbol1 = QLabel(self.illustration1)
        self.symbol1.setObjectName(u"symbol1")
        self.symbol1.setMinimumSize(QSize(28, 28))
        self.symbol1.setMaximumSize(QSize(28, 28))

        self.layout_illustration1.addWidget(self.symbol1)

        self.pad12 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_illustration1.addItem(self.pad12)


        self.layout_hourCell1.addWidget(self.illustration1)

        self.degree1 = QLabel(self.hourCell1)
        self.degree1.setObjectName(u"degree1")
        self.degree1.setAlignment(Qt.AlignCenter)

        self.layout_hourCell1.addWidget(self.degree1)

        self.rain1 = QLabel(self.hourCell1)
        self.rain1.setObjectName(u"rain1")
        self.rain1.setAlignment(Qt.AlignCenter)

        self.layout_hourCell1.addWidget(self.rain1)


        self.layout_hourlyRow.addWidget(self.hourCell1)

        self.hourCell2 = QFrame(self.hourlyRow)
        self.hourCell2.setObjectName(u"hourCell2")
        self.layout_hourCell2 = QVBoxLayout(self.hourCell2)
        self.layout_hourCell2.setSpacing(0)
        self.layout_hourCell2.setObjectName(u"layout_hourCell2")
        self.layout_hourCell2.setContentsMargins(0, 0, 0, 0)
        self.hour2 = QLabel(self.hourCell2)
        self.hour2.setObjectName(u"hour2")
        self.hour2.setAlignment(Qt.AlignCenter)

        self.layout_hourCell2.addWidget(self.hour2)

        self.illustration2 = QFrame(self.hourCell2)
        self.illustration2.setObjectName(u"illustration2")
        self.illustration2.setMaximumSize(QSize(16777215, 28))
        self.illustration2.setMinimumSize(QSize(0, 28))
        self.layout_illustration2 = QHBoxLayout(self.illustration2)
        self.layout_illustration2.setSpacing(0)
        self.layout_illustration2.setObjectName(u"layout_illustration2")
        self.layout_illustration2.setContentsMargins(0, 0, 0, 0)
        self.pad13 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_illustration2.addItem(self.pad13)

        self.symbol2 = QLabel(self.illustration2)
        self.symbol2.setObjectName(u"symbol2")
        self.symbol2.setMinimumSize(QSize(28, 28))
        self.symbol2.setMaximumSize(QSize(28, 28))

        self.layout_illustration2.addWidget(self.symbol2)

        self.pad14 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_illustration2.addItem(self.pad14)


        self.layout_hourCell2.addWidget(self.illustration2)

        self.degree2 = QLabel(self.hourCell2)
        self.degree2.setObjectName(u"degree2")
        self.degree2.setAlignment(Qt.AlignCenter)

        self.layout_hourCell2.addWidget(self.degree2)

        self.rain2 = QLabel(self.hourCell2)
        self.rain2.setObjectName(u"rain2")
        self.rain2.setAlignment(Qt.AlignCenter)

        self.layout_hourCell2.addWidget(self.rain2)


        self.layout_hourlyRow.addWidget(self.hourCell2)

        self.hourCell3 = QFrame(self.hourlyRow)
        self.hourCell3.setObjectName(u"hourCell3")
        self.layout_hourCell3 = QVBoxLayout(self.hourCell3)
        self.layout_hourCell3.setSpacing(0)
        self.layout_hourCell3.setObjectName(u"layout_hourCell3")
        self.layout_hourCell3.setContentsMargins(0, 0, 0, 0)
        self.hour3 = QLabel(self.hourCell3)
        self.hour3.setObjectName(u"hour3")
        self.hour3.setAlignment(Qt.AlignCenter)

        self.layout_hourCell3.addWidget(self.hour3)

        self.illustration3 = QFrame(self.hourCell3)
        self.illustration3.setObjectName(u"illustration3")
        self.illustration3.setMaximumSize(QSize(16777215, 28))
        self.illustration3.setMinimumSize(QSize(0, 28))
        self.layout_illustration3 = QHBoxLayout(self.illustration3)
        self.layout_illustration3.setSpacing(0)
        self.layout_illustration3.setObjectName(u"layout_illustration3")
        self.layout_illustration3.setContentsMargins(0, 0, 0, 0)
        self.pad15 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_illustration3.addItem(self.pad15)

        self.symbol3 = QLabel(self.illustration3)
        self.symbol3.setObjectName(u"symbol3")
        self.symbol3.setMinimumSize(QSize(28, 28))
        self.symbol3.setMaximumSize(QSize(28, 28))

        self.layout_illustration3.addWidget(self.symbol3)

        self.pad16 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_illustration3.addItem(self.pad16)


        self.layout_hourCell3.addWidget(self.illustration3)

        self.degree3 = QLabel(self.hourCell3)
        self.degree3.setObjectName(u"degree3")
        self.degree3.setAlignment(Qt.AlignCenter)

        self.layout_hourCell3.addWidget(self.degree3)

        self.rain3 = QLabel(self.hourCell3)
        self.rain3.setObjectName(u"rain3")
        self.rain3.setAlignment(Qt.AlignCenter)

        self.layout_hourCell3.addWidget(self.rain3)


        self.layout_hourlyRow.addWidget(self.hourCell3)

        self.hourCell4 = QFrame(self.hourlyRow)
        self.hourCell4.setObjectName(u"hourCell4")
        self.layout_hourCell4 = QVBoxLayout(self.hourCell4)
        self.layout_hourCell4.setSpacing(0)
        self.layout_hourCell4.setObjectName(u"layout_hourCell4")
        self.layout_hourCell4.setContentsMargins(0, 0, 0, 0)
        self.hour4 = QLabel(self.hourCell4)
        self.hour4.setObjectName(u"hour4")
        self.hour4.setAlignment(Qt.AlignCenter)

        self.layout_hourCell4.addWidget(self.hour4)

        self.illustration4 = QFrame(self.hourCell4)
        self.illustration4.setObjectName(u"illustration4")
        self.illustration4.setMaximumSize(QSize(16777215, 28))
        self.illustration4.setMinimumSize(QSize(0, 28))
        self.layout_illustration4 = QHBoxLayout(self.illustration4)
        self.layout_illustration4.setSpacing(0)
        self.layout_illustration4.setObjectName(u"layout_illustration4")
        self.layout_illustration4.setContentsMargins(0, 0, 0, 0)
        self.pad17 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_illustration4.addItem(self.pad17)

        self.symbol4 = QLabel(self.illustration4)
        self.symbol4.setObjectName(u"symbol4")
        self.symbol4.setMinimumSize(QSize(28, 28))
        self.symbol4.setMaximumSize(QSize(28, 28))

        self.layout_illustration4.addWidget(self.symbol4)

        self.pad18 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_illustration4.addItem(self.pad18)


        self.layout_hourCell4.addWidget(self.illustration4)

        self.degree4 = QLabel(self.hourCell4)
        self.degree4.setObjectName(u"degree4")
        self.degree4.setAlignment(Qt.AlignCenter)

        self.layout_hourCell4.addWidget(self.degree4)

        self.rain4 = QLabel(self.hourCell4)
        self.rain4.setObjectName(u"rain4")
        self.rain4.setAlignment(Qt.AlignCenter)

        self.layout_hourCell4.addWidget(self.rain4)


        self.layout_hourlyRow.addWidget(self.hourCell4)

        self.layout_hourlyRow.setStretch(0, 1)
        self.layout_hourlyRow.setStretch(1, 1)
        self.layout_hourlyRow.setStretch(2, 1)
        self.layout_hourlyRow.setStretch(3, 1)
        self.layout_hourlyRow.setStretch(4, 1)

        self.layout_forecast.addWidget(self.hourlyRow)

        self.layout_forecast.setStretch(0, 9)
        self.layout_forecast.setStretch(2, 10)
        self.weatherViews.addWidget(self.forecast)
        self.emptyForecast = QWidget()
        self.emptyForecast.setObjectName(u"emptyForecast")
        self.layout_emptyForecast = QVBoxLayout(self.emptyForecast)
        self.layout_emptyForecast.setSpacing(8)
        self.layout_emptyForecast.setObjectName(u"layout_emptyForecast")
        self.layout_emptyForecast.setContentsMargins(5, 5, 5, 5)
        self.pad19 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_emptyForecast.addItem(self.pad19)

        self.sky = QFrame(self.emptyForecast)
        self.sky.setObjectName(u"sky")
        self.layout_sky = QHBoxLayout(self.sky)
        self.layout_sky.setSpacing(9)
        self.layout_sky.setObjectName(u"layout_sky")
        self.layout_sky.setContentsMargins(0, 0, 0, 0)
        self.pad20 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_sky.addItem(self.pad20)

        self.weatherPlaceholder = QLabel(self.sky)
        self.weatherPlaceholder.setObjectName(u"weatherPlaceholder")
        self.weatherPlaceholder.setMinimumSize(QSize(62, 62))
        self.weatherPlaceholder.setMaximumSize(QSize(62, 62))

        self.layout_sky.addWidget(self.weatherPlaceholder)

        self.pad21 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_sky.addItem(self.pad21)


        self.layout_emptyForecast.addWidget(self.sky)

        self.weatherMessage = QLabel(self.emptyForecast)
        self.weatherMessage.setObjectName(u"weatherMessage")
        self.weatherMessage.setAlignment(Qt.AlignCenter)

        self.layout_emptyForecast.addWidget(self.weatherMessage)

        self.weatherHint = QLabel(self.emptyForecast)
        self.weatherHint.setObjectName(u"weatherHint")
        self.weatherHint.setAlignment(Qt.AlignCenter)

        self.layout_emptyForecast.addWidget(self.weatherHint)

        self.pad22 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_emptyForecast.addItem(self.pad22)

        self.weatherViews.addWidget(self.emptyForecast)

        self.layout_outdoor.addWidget(self.weatherViews)

        self.weatherFoot = QFrame(self.outdoor)
        self.weatherFoot.setObjectName(u"weatherFoot")
        self.layout_weatherFoot = QHBoxLayout(self.weatherFoot)
        self.layout_weatherFoot.setSpacing(5)
        self.layout_weatherFoot.setObjectName(u"layout_weatherFoot")
        self.layout_weatherFoot.setContentsMargins(0, 0, 0, 0)
        self.attribution = QLabel(self.weatherFoot)
        self.attribution.setObjectName(u"attribution")
        self.attribution.setOpenExternalLinks(True)

        self.layout_weatherFoot.addWidget(self.attribution)

        self.pad23 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_weatherFoot.addItem(self.pad23)

        self.wxStamp = QLabel(self.weatherFoot)
        self.wxStamp.setObjectName(u"wxStamp")

        self.layout_weatherFoot.addWidget(self.wxStamp)


        self.layout_outdoor.addWidget(self.weatherFoot)


        self.dashboardGrid.addWidget(self.outdoor, 0, 1, 1, 1)

        self.chartCard = QFrame(self.overview)
        self.chartCard.setObjectName(u"chartCard")
        self.layout_chartCard = QVBoxLayout(self.chartCard)
        self.layout_chartCard.setSpacing(5)
        self.layout_chartCard.setObjectName(u"layout_chartCard")
        self.layout_chartCard.setContentsMargins(16, 12, 16, 11)
        self.plotHeader = QFrame(self.chartCard)
        self.plotHeader.setObjectName(u"plotHeader")
        self.layout_plotHeader = QHBoxLayout(self.plotHeader)
        self.layout_plotHeader.setSpacing(8)
        self.layout_plotHeader.setObjectName(u"layout_plotHeader")
        self.layout_plotHeader.setContentsMargins(0, 0, 0, 0)
        self.plotTitle = QLabel(self.plotHeader)
        self.plotTitle.setObjectName(u"plotTitle")

        self.layout_plotHeader.addWidget(self.plotTitle)

        self.sourceButtons = QFrame(self.plotHeader)
        self.sourceButtons.setObjectName(u"sourceButtons")
        self.layout_sourceButtons = QHBoxLayout(self.sourceButtons)
        self.layout_sourceButtons.setSpacing(1)
        self.layout_sourceButtons.setObjectName(u"layout_sourceButtons")
        self.layout_sourceButtons.setContentsMargins(2, 2, 2, 2)
        self.indoorBtn = QPushButton(self.sourceButtons)
        self.indoorBtn.setObjectName(u"indoorBtn")
        self.indoorBtn.setAutoExclusive(True)
        self.indoorBtn.setCheckable(True)
        self.indoorBtn.setChecked(True)
        self.indoorBtn.setMinimumSize(QSize(0, 30))
        self.indoorBtn.setMaximumSize(QSize(16777215, 30))
        self.indoorBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_sourceButtons.addWidget(self.indoorBtn)

        self.outdoorBtn = QPushButton(self.sourceButtons)
        self.outdoorBtn.setObjectName(u"outdoorBtn")
        self.outdoorBtn.setAutoExclusive(True)
        self.outdoorBtn.setCheckable(True)
        self.outdoorBtn.setMinimumSize(QSize(0, 30))
        self.outdoorBtn.setMaximumSize(QSize(16777215, 30))
        self.outdoorBtn.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_sourceButtons.addWidget(self.outdoorBtn)


        self.layout_plotHeader.addWidget(self.sourceButtons)

        self.pad24 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_plotHeader.addItem(self.pad24)

        self.segments = QFrame(self.plotHeader)
        self.segments.setObjectName(u"segments")
        self.layout_segments = QHBoxLayout(self.segments)
        self.layout_segments.setSpacing(1)
        self.layout_segments.setObjectName(u"layout_segments")
        self.layout_segments.setContentsMargins(2, 2, 2, 2)
        self.mainTemp = QPushButton(self.segments)
        self.mainTemp.setObjectName(u"mainTemp")
        self.mainTemp.setAutoExclusive(True)
        self.mainTemp.setCheckable(True)
        self.mainTemp.setChecked(True)
        self.mainTemp.setMinimumSize(QSize(0, 30))
        self.mainTemp.setMaximumSize(QSize(16777215, 30))
        self.mainTemp.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_segments.addWidget(self.mainTemp)

        self.mainHum = QPushButton(self.segments)
        self.mainHum.setObjectName(u"mainHum")
        self.mainHum.setAutoExclusive(True)
        self.mainHum.setCheckable(True)
        self.mainHum.setMinimumSize(QSize(0, 30))
        self.mainHum.setMaximumSize(QSize(16777215, 30))
        self.mainHum.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_segments.addWidget(self.mainHum)


        self.layout_plotHeader.addWidget(self.segments)

        self.mainRange = QComboBox(self.plotHeader)
        self.mainRange.addItem("")
        self.mainRange.addItem("")
        self.mainRange.addItem("")
        self.mainRange.setObjectName(u"mainRange")
        self.mainRange.setMinimumSize(QSize(113, 36))
        self.mainRange.setMaximumSize(QSize(113, 36))

        self.layout_plotHeader.addWidget(self.mainRange)


        self.layout_chartCard.addWidget(self.plotHeader)

        self.plotLine = QFrame(self.chartCard)
        self.plotLine.setObjectName(u"plotLine")
        self.plotLine.setMinimumSize(QSize(0, 96))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.plotLine.sizePolicy().hasHeightForWidth())
        self.plotLine.setSizePolicy(sizePolicy)
        self.plotLayout = QVBoxLayout(self.plotLine)
        self.plotLayout.setSpacing(0)
        self.plotLayout.setObjectName(u"plotLayout")
        self.plotLayout.setContentsMargins(0, 0, 0, 0)
        self.plotHint = QLabel(self.plotLine)
        self.plotHint.setObjectName(u"plotHint")
        self.plotHint.setAlignment(Qt.AlignCenter)

        self.plotLayout.addWidget(self.plotHint)


        self.layout_chartCard.addWidget(self.plotLine)

        self.mainLegend = QFrame(self.chartCard)
        self.mainLegend.setObjectName(u"mainLegend")
        self.layout_mainLegend = QHBoxLayout(self.mainLegend)
        self.layout_mainLegend.setSpacing(7)
        self.layout_mainLegend.setObjectName(u"layout_mainLegend")
        self.layout_mainLegend.setContentsMargins(0, 0, 0, 0)
        self.mainColor = QLabel(self.mainLegend)
        self.mainColor.setObjectName(u"mainColor")

        self.layout_mainLegend.addWidget(self.mainColor)

        self.mainLegendText = QLabel(self.mainLegend)
        self.mainLegendText.setObjectName(u"mainLegendText")

        self.layout_mainLegend.addWidget(self.mainLegendText)

        self.mainDash = QLabel(self.mainLegend)
        self.mainDash.setObjectName(u"mainDash")

        self.layout_mainLegend.addWidget(self.mainDash)

        self.mainDashLabel = QLabel(self.mainLegend)
        self.mainDashLabel.setObjectName(u"mainDashLabel")

        self.layout_mainLegend.addWidget(self.mainDashLabel)

        self.pad25 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_mainLegend.addItem(self.pad25)

        self.rangeSummary = QLabel(self.mainLegend)
        self.rangeSummary.setObjectName(u"rangeSummary")

        self.layout_mainLegend.addWidget(self.rangeSummary)


        self.layout_chartCard.addWidget(self.mainLegend)


        self.dashboardGrid.addWidget(self.chartCard, 1, 0, 1, 1)

        self.controls = QFrame(self.overview)
        self.controls.setObjectName(u"controls")
        self.layout_controls = QVBoxLayout(self.controls)
        self.layout_controls.setSpacing(8)
        self.layout_controls.setObjectName(u"layout_controls")
        self.layout_controls.setContentsMargins(0, 0, 0, 0)
        self.devicesBar = QFrame(self.controls)
        self.devicesBar.setObjectName(u"devicesBar")
        self.layout_devicesBar = QHBoxLayout(self.devicesBar)
        self.layout_devicesBar.setSpacing(9)
        self.layout_devicesBar.setObjectName(u"layout_devicesBar")
        self.layout_devicesBar.setContentsMargins(0, 0, 0, 0)
        self.quickTitle = QLabel(self.devicesBar)
        self.quickTitle.setObjectName(u"quickTitle")

        self.layout_devicesBar.addWidget(self.quickTitle)

        self.pad26 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_devicesBar.addItem(self.pad26)

        self.count = QLabel(self.devicesBar)
        self.count.setObjectName(u"count")

        self.layout_devicesBar.addWidget(self.count)


        self.layout_controls.addWidget(self.devicesBar)

        self.quickTiles = QFrame(self.controls)
        self.quickTiles.setObjectName(u"quickTiles")
        self.layout_quickTiles = QHBoxLayout(self.quickTiles)
        self.layout_quickTiles.setSpacing(10)
        self.layout_quickTiles.setObjectName(u"layout_quickTiles")
        self.layout_quickTiles.setContentsMargins(0, 0, 0, 0)
        self.acQuickCard = QFrame(self.quickTiles)
        self.acQuickCard.setObjectName(u"acQuickCard")
        self.layout_acQuickCard = QHBoxLayout(self.acQuickCard)
        self.layout_acQuickCard.setSpacing(4)
        self.layout_acQuickCard.setObjectName(u"layout_acQuickCard")
        self.layout_acQuickCard.setContentsMargins(6, 4, 9, 4)
        self.acArt = QFrame(self.acQuickCard)
        self.acArt.setObjectName(u"acArt")
        self.acArt.setMinimumSize(QSize(79, 50))
        self.acArt.setMaximumSize(QSize(79, 50))

        self.layout_acQuickCard.addWidget(self.acArt)

        self.acQuickControls = QFrame(self.acQuickCard)
        self.acQuickControls.setObjectName(u"acQuickControls")
        self.layout_acQuickControls = QVBoxLayout(self.acQuickControls)
        self.layout_acQuickControls.setSpacing(6)
        self.layout_acQuickControls.setObjectName(u"layout_acQuickControls")
        self.layout_acQuickControls.setContentsMargins(0, 0, 0, 0)
        self.pad27 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_acQuickControls.addItem(self.pad27)

        self.acLabel = QLabel(self.acQuickControls)
        self.acLabel.setObjectName(u"acLabel")

        self.layout_acQuickControls.addWidget(self.acLabel)

        self.acSwitch = QCheckBox(self.acQuickControls)
        self.acSwitch.setObjectName(u"acSwitch")
        self.acSwitch.setMinimumSize(QSize(44, 28))
        self.acSwitch.setMaximumSize(QSize(44, 28))
        self.acSwitch.setChecked(True)
        self.acSwitch.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_acQuickControls.addWidget(self.acSwitch)

        self.pad28 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_acQuickControls.addItem(self.pad28)


        self.layout_acQuickCard.addWidget(self.acQuickControls)


        self.layout_quickTiles.addWidget(self.acQuickCard)

        self.fanQuickCard = QFrame(self.quickTiles)
        self.fanQuickCard.setObjectName(u"fanQuickCard")
        self.layout_fanQuickCard = QHBoxLayout(self.fanQuickCard)
        self.layout_fanQuickCard.setSpacing(4)
        self.layout_fanQuickCard.setObjectName(u"layout_fanQuickCard")
        self.layout_fanQuickCard.setContentsMargins(6, 4, 9, 4)
        self.fanArt = QFrame(self.fanQuickCard)
        self.fanArt.setObjectName(u"fanArt")
        self.fanArt.setMinimumSize(QSize(58, 68))
        self.fanArt.setMaximumSize(QSize(58, 68))

        self.layout_fanQuickCard.addWidget(self.fanArt)

        self.fanQuickControls = QFrame(self.fanQuickCard)
        self.fanQuickControls.setObjectName(u"fanQuickControls")
        self.layout_fanQuickControls = QVBoxLayout(self.fanQuickControls)
        self.layout_fanQuickControls.setSpacing(6)
        self.layout_fanQuickControls.setObjectName(u"layout_fanQuickControls")
        self.layout_fanQuickControls.setContentsMargins(0, 0, 0, 0)
        self.pad29 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_fanQuickControls.addItem(self.pad29)

        self.fanLabel = QLabel(self.fanQuickControls)
        self.fanLabel.setObjectName(u"fanLabel")

        self.layout_fanQuickControls.addWidget(self.fanLabel)

        self.fanSwitch = QCheckBox(self.fanQuickControls)
        self.fanSwitch.setObjectName(u"fanSwitch")
        self.fanSwitch.setMinimumSize(QSize(44, 28))
        self.fanSwitch.setMaximumSize(QSize(44, 28))
        self.fanSwitch.setChecked(True)
        self.fanSwitch.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_fanQuickControls.addWidget(self.fanSwitch)

        self.pad30 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_fanQuickControls.addItem(self.pad30)


        self.layout_fanQuickCard.addWidget(self.fanQuickControls)


        self.layout_quickTiles.addWidget(self.fanQuickCard)

        self.lightQuickCard = QFrame(self.quickTiles)
        self.lightQuickCard.setObjectName(u"lightQuickCard")
        self.layout_lightQuickCard = QHBoxLayout(self.lightQuickCard)
        self.layout_lightQuickCard.setSpacing(4)
        self.layout_lightQuickCard.setObjectName(u"layout_lightQuickCard")
        self.layout_lightQuickCard.setContentsMargins(6, 4, 9, 4)
        self.lightArt = QFrame(self.lightQuickCard)
        self.lightArt.setObjectName(u"lightArt")
        self.lightArt.setMinimumSize(QSize(56, 68))
        self.lightArt.setMaximumSize(QSize(56, 68))

        self.layout_lightQuickCard.addWidget(self.lightArt)

        self.lightQuickControls = QFrame(self.lightQuickCard)
        self.lightQuickControls.setObjectName(u"lightQuickControls")
        self.layout_lightQuickControls = QVBoxLayout(self.lightQuickControls)
        self.layout_lightQuickControls.setSpacing(6)
        self.layout_lightQuickControls.setObjectName(u"layout_lightQuickControls")
        self.layout_lightQuickControls.setContentsMargins(0, 0, 0, 0)
        self.pad31 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_lightQuickControls.addItem(self.pad31)

        self.lightLabel = QLabel(self.lightQuickControls)
        self.lightLabel.setObjectName(u"lightLabel")

        self.layout_lightQuickControls.addWidget(self.lightLabel)

        self.lightSwitch = QCheckBox(self.lightQuickControls)
        self.lightSwitch.setObjectName(u"lightSwitch")
        self.lightSwitch.setMinimumSize(QSize(44, 28))
        self.lightSwitch.setMaximumSize(QSize(44, 28))
        self.lightSwitch.setChecked(True)
        self.lightSwitch.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_lightQuickControls.addWidget(self.lightSwitch)

        self.pad32 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_lightQuickControls.addItem(self.pad32)


        self.layout_lightQuickCard.addWidget(self.lightQuickControls)


        self.layout_quickTiles.addWidget(self.lightQuickCard)

        self.dryQuickCard = QFrame(self.quickTiles)
        self.dryQuickCard.setObjectName(u"dryQuickCard")
        self.layout_dryQuickCard = QHBoxLayout(self.dryQuickCard)
        self.layout_dryQuickCard.setSpacing(4)
        self.layout_dryQuickCard.setObjectName(u"layout_dryQuickCard")
        self.layout_dryQuickCard.setContentsMargins(6, 4, 9, 4)
        self.dryArt = QFrame(self.dryQuickCard)
        self.dryArt.setObjectName(u"dryArt")
        self.dryArt.setMinimumSize(QSize(56, 68))
        self.dryArt.setMaximumSize(QSize(56, 68))

        self.layout_dryQuickCard.addWidget(self.dryArt)

        self.dryQuickControls = QFrame(self.dryQuickCard)
        self.dryQuickControls.setObjectName(u"dryQuickControls")
        self.layout_dryQuickControls = QVBoxLayout(self.dryQuickControls)
        self.layout_dryQuickControls.setSpacing(6)
        self.layout_dryQuickControls.setObjectName(u"layout_dryQuickControls")
        self.layout_dryQuickControls.setContentsMargins(0, 0, 0, 0)
        self.pad33 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_dryQuickControls.addItem(self.pad33)

        self.dryLabel = QLabel(self.dryQuickControls)
        self.dryLabel.setObjectName(u"dryLabel")

        self.layout_dryQuickControls.addWidget(self.dryLabel)

        self.drySwitch = QCheckBox(self.dryQuickControls)
        self.drySwitch.setObjectName(u"drySwitch")
        self.drySwitch.setMinimumSize(QSize(44, 28))
        self.drySwitch.setMaximumSize(QSize(44, 28))
        self.drySwitch.setChecked(True)
        self.drySwitch.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_dryQuickControls.addWidget(self.drySwitch)

        self.pad34 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_dryQuickControls.addItem(self.pad34)


        self.layout_dryQuickCard.addWidget(self.dryQuickControls)


        self.layout_quickTiles.addWidget(self.dryQuickCard)

        self.layout_quickTiles.setStretch(0, 1)
        self.layout_quickTiles.setStretch(1, 1)
        self.layout_quickTiles.setStretch(2, 1)
        self.layout_quickTiles.setStretch(3, 1)

        self.layout_controls.addWidget(self.quickTiles)

        self.layout_controls.setStretch(1, 1)

        self.dashboardGrid.addWidget(self.controls, 2, 0, 1, 1)

        self.aiCard = QFrame(self.overview)
        self.aiCard.setObjectName(u"aiCard")
        self.aiCard.setMinimumSize(QSize(0, 339))
        self.layout_aiCard = QVBoxLayout(self.aiCard)
        self.layout_aiCard.setSpacing(6)
        self.layout_aiCard.setObjectName(u"layout_aiCard")
        self.layout_aiCard.setContentsMargins(18, 11, 18, 12)
        self.aiTitleRow = QFrame(self.aiCard)
        self.aiTitleRow.setObjectName(u"aiTitleRow")
        self.layout_aiTitleRow = QHBoxLayout(self.aiTitleRow)
        self.layout_aiTitleRow.setSpacing(7)
        self.layout_aiTitleRow.setObjectName(u"layout_aiTitleRow")
        self.layout_aiTitleRow.setContentsMargins(0, 0, 0, 0)
        self.spark = QLabel(self.aiTitleRow)
        self.spark.setObjectName(u"spark")
        self.spark.setMinimumSize(QSize(25, 25))
        self.spark.setMaximumSize(QSize(25, 25))

        self.layout_aiTitleRow.addWidget(self.spark)

        self.aiTitle = QLabel(self.aiTitleRow)
        self.aiTitle.setObjectName(u"aiTitle")

        self.layout_aiTitleRow.addWidget(self.aiTitle)

        self.pad35 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_aiTitleRow.addItem(self.pad35)

        self.aiSettings = QPushButton(self.aiTitleRow)
        self.aiSettings.setObjectName(u"aiSettings")
        icon2 = QIcon()
        icon2.addFile(u":/assets/settings.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.aiSettings.setIcon(icon2)
        self.aiSettings.setIconSize(QSize(20, 20))
        self.aiSettings.setMinimumSize(QSize(30, 30))
        self.aiSettings.setMaximumSize(QSize(30, 30))
        self.aiSettings.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_aiTitleRow.addWidget(self.aiSettings)

        self.newChat = QPushButton(self.aiTitleRow)
        self.newChat.setObjectName(u"newChat")
        icon3 = QIcon()
        icon3.addFile(u":/assets/reset.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.newChat.setIcon(icon3)
        self.newChat.setIconSize(QSize(20, 20))
        self.newChat.setMinimumSize(QSize(30, 30))
        self.newChat.setMaximumSize(QSize(30, 30))
        self.newChat.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_aiTitleRow.addWidget(self.newChat)


        self.layout_aiCard.addWidget(self.aiTitleRow)

        self.modelRow = QFrame(self.aiCard)
        self.modelRow.setObjectName(u"modelRow")
        self.layout_modelRow = QHBoxLayout(self.modelRow)
        self.layout_modelRow.setSpacing(7)
        self.layout_modelRow.setObjectName(u"layout_modelRow")
        self.layout_modelRow.setContentsMargins(0, 0, 0, 0)
        self.modelStatus = QLabel(self.modelRow)
        self.modelStatus.setObjectName(u"modelStatus")

        self.layout_modelRow.addWidget(self.modelStatus)


        self.layout_aiCard.addWidget(self.modelRow)

        self.chatRule = QFrame(self.aiCard)
        self.chatRule.setObjectName(u"chatRule")
        self.chatRule.setMinimumSize(QSize(0, 1))
        self.chatRule.setMaximumSize(QSize(16777215, 1))

        self.layout_aiCard.addWidget(self.chatRule)

        self.assistantViews = QStackedWidget(self.aiCard)
        self.assistantViews.setObjectName(u"assistantViews")
        self.conversation = QWidget()
        self.conversation.setObjectName(u"conversation")
        self.layout_conversation = QVBoxLayout(self.conversation)
        self.layout_conversation.setSpacing(6)
        self.layout_conversation.setObjectName(u"layout_conversation")
        self.layout_conversation.setContentsMargins(0, 0, 0, 0)
        self.chatViews = QStackedWidget(self.conversation)
        self.chatViews.setObjectName(u"chatViews")
        self.startChat = QWidget()
        self.startChat.setObjectName(u"startChat")
        self.layout_startChat = QVBoxLayout(self.startChat)
        self.layout_startChat.setSpacing(8)
        self.layout_startChat.setObjectName(u"layout_startChat")
        self.layout_startChat.setContentsMargins(0, 0, 0, 0)
        self.pad36 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_startChat.addItem(self.pad36)

        self.welcomeTitle = QLabel(self.startChat)
        self.welcomeTitle.setObjectName(u"welcomeTitle")

        self.layout_startChat.addWidget(self.welcomeTitle)

        self.welcomeHint = QLabel(self.startChat)
        self.welcomeHint.setObjectName(u"welcomeHint")
        self.welcomeHint.setWordWrap(True)

        self.layout_startChat.addWidget(self.welcomeHint)

        self.aiGap = QWidget(self.startChat)
        self.aiGap.setObjectName(u"aiGap")
        self.aiGap.setMinimumSize(QSize(0, 2))
        self.aiGap.setMaximumSize(QSize(16777215, 6))

        self.layout_startChat.addWidget(self.aiGap)

        self.suggest0 = QPushButton(self.startChat)
        self.suggest0.setObjectName(u"suggest0")
        self.suggest0.setMinimumSize(QSize(0, 37))
        self.suggest0.setMaximumSize(QSize(16777215, 37))
        self.suggest0.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_startChat.addWidget(self.suggest0)

        self.suggest1 = QPushButton(self.startChat)
        self.suggest1.setObjectName(u"suggest1")
        self.suggest1.setMinimumSize(QSize(0, 37))
        self.suggest1.setMaximumSize(QSize(16777215, 37))
        self.suggest1.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_startChat.addWidget(self.suggest1)

        self.pad37 = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.layout_startChat.addItem(self.pad37)

        self.chatViews.addWidget(self.startChat)
        self.messages = QTextBrowser()
        self.messages.setObjectName(u"messages")
        self.messages.setOpenLinks(False)
        self.messages.setOpenExternalLinks(False)
        self.messages.setMinimumSize(QSize(0, 120))
        self.chatViews.addWidget(self.messages)

        self.layout_conversation.addWidget(self.chatViews)

        self.compose = QFrame(self.conversation)
        self.compose.setObjectName(u"compose")
        self.layout_compose = QHBoxLayout(self.compose)
        self.layout_compose.setSpacing(8)
        self.layout_compose.setObjectName(u"layout_compose")
        self.layout_compose.setContentsMargins(0, 0, 0, 0)
        self.question = QLineEdit(self.compose)
        self.question.setObjectName(u"question")
        self.question.setMinimumSize(QSize(0, 40))
        self.question.setMaximumSize(QSize(16777215, 40))
        self.question.setMaxLength(1200)

        self.layout_compose.addWidget(self.question)

        self.send = QPushButton(self.compose)
        self.send.setObjectName(u"send")
        icon4 = QIcon()
        icon4.addFile(u":/assets/send.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.send.setIcon(icon4)
        self.send.setIconSize(QSize(23, 23))
        self.send.setMinimumSize(QSize(42, 40))
        self.send.setMaximumSize(QSize(42, 40))
        self.send.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_compose.addWidget(self.send)

        self.layout_compose.setStretch(0, 1)

        self.layout_conversation.addWidget(self.compose)

        self.assistantViews.addWidget(self.conversation)
        self.modelSettings = QFrame()
        self.modelSettings.setObjectName(u"modelSettings")
        self.layout_modelSettings = QVBoxLayout(self.modelSettings)
        self.layout_modelSettings.setSpacing(6)
        self.layout_modelSettings.setObjectName(u"layout_modelSettings")
        self.layout_modelSettings.setContentsMargins(0, 0, 0, 0)
        self.chooseProvider = QComboBox(self.modelSettings)
        self.chooseProvider.addItem("")
        self.chooseProvider.addItem("")
        self.chooseProvider.setObjectName(u"chooseProvider")
        self.chooseProvider.setMinimumSize(QSize(0, 36))

        self.layout_modelSettings.addWidget(self.chooseProvider)

        self.providerPages = QStackedWidget(self.modelSettings)
        self.providerPages.setObjectName(u"providerPages")
        self.geminiPage = QWidget()
        self.geminiPage.setObjectName(u"geminiPage")
        self.layout_geminiPage = QVBoxLayout(self.geminiPage)
        self.layout_geminiPage.setSpacing(6)
        self.layout_geminiPage.setObjectName(u"layout_geminiPage")
        self.layout_geminiPage.setContentsMargins(0, 0, 0, 0)
        self.layout_keyTitle = QHBoxLayout()
        self.layout_keyTitle.setObjectName(u"layout_keyTitle")
        self.keyLabel = QLabel(self.geminiPage)
        self.keyLabel.setObjectName(u"keyLabel")

        self.layout_keyTitle.addWidget(self.keyLabel)

        self.keyLink = QLabel(self.geminiPage)
        self.keyLink.setObjectName(u"keyLink")
        self.keyLink.setAlignment(Qt.AlignRight|Qt.AlignVCenter)
        self.keyLink.setOpenExternalLinks(True)

        self.layout_keyTitle.addWidget(self.keyLink)


        self.layout_geminiPage.addLayout(self.layout_keyTitle)

        self.geminiKey = QLineEdit(self.geminiPage)
        self.geminiKey.setObjectName(u"geminiKey")
        self.geminiKey.setReadOnly(True)
        self.geminiKey.setMinimumSize(QSize(0, 36))
        self.geminiKey.setEchoMode(QLineEdit.Password)
        self.geminiKey.setMaxLength(512)
        self.geminiKey.setClearButtonEnabled(True)

        self.layout_geminiPage.addWidget(self.geminiKey)

        self.geminiInfo = QLabel(self.geminiPage)
        self.geminiInfo.setObjectName(u"geminiInfo")
        self.geminiInfo.setWordWrap(True)

        self.layout_geminiPage.addWidget(self.geminiInfo)

        self.providerPages.addWidget(self.geminiPage)
        self.ollamaPage = QWidget()
        self.ollamaPage.setObjectName(u"ollamaPage")
        self.layout_ollamaPage = QVBoxLayout(self.ollamaPage)
        self.layout_ollamaPage.setSpacing(6)
        self.layout_ollamaPage.setObjectName(u"layout_ollamaPage")
        self.layout_ollamaPage.setContentsMargins(0, 0, 0, 0)
        self.chooseModelLabel = QLabel(self.ollamaPage)
        self.chooseModelLabel.setObjectName(u"chooseModelLabel")

        self.layout_ollamaPage.addWidget(self.chooseModelLabel)

        self.chooseModel = QComboBox(self.ollamaPage)
        self.chooseModel.addItem("")
        self.chooseModel.addItem("")
        self.chooseModel.setObjectName(u"chooseModel")
        self.chooseModel.setMinimumSize(QSize(0, 36))

        self.layout_ollamaPage.addWidget(self.chooseModel)

        self.guide = QLabel(self.ollamaPage)
        self.guide.setObjectName(u"guide")
        self.guide.setWordWrap(True)
        self.guide.setOpenExternalLinks(True)

        self.layout_ollamaPage.addWidget(self.guide)

        self.providerPages.addWidget(self.ollamaPage)

        self.layout_modelSettings.addWidget(self.providerPages)

        self.setupStatus = QLabel(self.modelSettings)
        self.setupStatus.setObjectName(u"setupStatus")
        self.setupStatus.setWordWrap(True)

        self.layout_modelSettings.addWidget(self.setupStatus)

        self.checkRow = QFrame(self.modelSettings)
        self.checkRow.setObjectName(u"checkRow")
        self.layout_checkRow = QHBoxLayout(self.checkRow)
        self.layout_checkRow.setSpacing(9)
        self.layout_checkRow.setObjectName(u"layout_checkRow")
        self.layout_checkRow.setContentsMargins(0, 0, 0, 0)
        self.check = QPushButton(self.checkRow)
        self.check.setObjectName(u"check")
        self.check.setMinimumSize(QSize(0, 39))
        self.check.setMaximumSize(QSize(16777215, 39))
        self.check.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_checkRow.addWidget(self.check)

        self.pad45 = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.layout_checkRow.addItem(self.pad45)

        self.doneSetup = QPushButton(self.checkRow)
        self.doneSetup.setObjectName(u"doneSetup")
        self.doneSetup.setMinimumSize(QSize(0, 39))
        self.doneSetup.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.layout_checkRow.addWidget(self.doneSetup)


        self.layout_modelSettings.addWidget(self.checkRow)

        self.assistantViews.addWidget(self.modelSettings)

        self.layout_aiCard.addWidget(self.assistantViews)


        self.dashboardGrid.addWidget(self.aiCard, 1, 1, 2, 1)

        self.dashboardGrid.setRowStretch(0, 40)
        self.dashboardGrid.setRowStretch(1, 36)
        self.dashboardGrid.setRowStretch(2, 20)
        self.dashboardGrid.setColumnStretch(0, 195)
        self.dashboardGrid.setColumnStretch(1, 100)
        self.dashboardGrid.setRowMinimumHeight(0, 250)

        self.layout_body.addWidget(self.overview)


        self.layout_NhaThongMinh.addWidget(self.body)

        self.layout_NhaThongMinh.setStretch(1, 1)
#if QT_CONFIG(shortcut)
        self.keyLabel.setBuddy(self.geminiKey)
        self.chooseModelLabel.setBuddy(self.chooseModel)
#endif // QT_CONFIG(shortcut)

        self.retranslateUi(NhaThongMinh)
        self.chooseProvider.currentIndexChanged.connect(self.providerPages.setCurrentIndex)
        self.newChat.clicked.connect(self.question.clear)
        self.tempSlider.valueChanged.connect(self.tempTarget.setValue)
        self.tempTarget.valueChanged.connect(self.tempSlider.setValue)
        self.humSlider.valueChanged.connect(self.humTarget.setValue)
        self.humTarget.valueChanged.connect(self.humSlider.setValue)

        self.weatherViews.setCurrentIndex(0)
        self.mainRange.setCurrentIndex(2)
        self.assistantViews.setCurrentIndex(0)
        self.chatViews.setCurrentIndex(0)
        self.providerPages.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(NhaThongMinh)
    # setupUi

    def retranslateUi(self, NhaThongMinh):
        NhaThongMinh.setWindowTitle(QCoreApplication.translate("NhaThongMinh", u"HCM-UTE  \u2022  Nh\u00e0 th\u00f4ng minh", None))
        NhaThongMinh.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QWidget { font-family:\"Segoe UI\"; font-size:15px; color:#15233f; }\n"
"QWidget#NhaThongMinh {background:#f4f7fa;}\n"
"QFrame#topBar {background:white;border-bottom:1px solid #dfe7ef;}\n"
"QLabel,QFrame,QStackedWidget {background:transparent;border:none;}\n"
"QPushButton, QComboBox, QLineEdit {background:#fff;border:1px solid #d8e1ea; border-radius:10px; padding:5px 12px; font-size:14px; font-weight:normal;}\n"
"QPushButton:hover,QComboBox:hover {background:#f0f6f8;}\n"
"QPushButton:focus,QLineEdit:focus,QComboBox:focus {border:1px solid #3bae9e;}\n"
"QPushButton#send,QPushButton#check {background:#6941ca;color:#fff;border:0;font-weight:bold;font-size:15px;}\n"
"QPushButton#send:hover,QPushButton#check:hover {background:#5433b2;}\n"
"QPushButton#indoorBtn,QPushButton#outdoorBtn,QPushButton#mainTemp,QPushButton#mainHum {background:transparent;border:none;font-size:14px;padding:3px 10px;}\n"
"QPushButton#indoorBtn:hover,QPushButton#outdoorBtn:hover,QPushButton#mainTemp:hover,QPushButton#mainHum:hover {color:#04"
                        "7f72;}\n"
"QPushButton#indoorBtn:checked,QPushButton#outdoorBtn:checked,QPushButton#mainTemp:checked,QPushButton#mainHum:checked {background:#058d7b;color:white;font-weight:bold;}\n"
"QPushButton#refresh,QPushButton#aiSettings,QPushButton#newChat {background:transparent;border:none;padding:0;}\n"
"QPushButton#refresh:hover,QPushButton#aiSettings:hover,QPushButton#newChat:hover {background:#e8eef4;}\n"
"QComboBox {padding:4px 30px 4px 11px;}\n"
"QComboBox#mainRange {padding:4px 12px 4px 11px;}\n"
"QComboBox::drop-down {width:26px;border:none;}\n"
"QComboBox::down-arrow {image:url(:/assets/down.png);width:14px;height:14px;}\n"
"QComboBox QAbstractItemView {background:white;color:#18243d;selection-background-color:#cceee6;selection-color:#0b5f50;}\n"
"QCheckBox {spacing:0px;}\n"
"QCheckBox::indicator {width:42px;height:24px;image:url(:/assets/off.png);}\n"
"QCheckBox::indicator:checked {image:url(:/assets/on.png);}\n"
"QToolTip {background:#182942;color:#fff;border:none;padding:6px;}\n"
"QTextBrowser {background:"
                        "transparent;border:0px;selection-background-color:#d2c6fc;selection-color:#161228;}\n"
"QPushButton#suggest0,QPushButton#suggest1 {background:white;color:#442e8b;border:1px solid #dad3f8; text-align:left;font-size:14px;}\n"
"QPushButton#suggest0:hover,QPushButton#suggest1:hover {background:#ede7ff;}\n"
"QPushButton:disabled {color:#8495ac;}\n"
"QPushButton#send:disabled,QPushButton#check:disabled {background:#9786cf;color:#fff;}\n"
"QScrollBar:vertical {background:transparent;width:7px;}\n"
"QScrollBar::handle:vertical {background:#cac3da; border-radius:3px; min-height:25px;}\n"
"QScrollBar::add-line:vertical,QScrollBar::sub-line:vertical {height:0;}\n"
"QPushButton#mainTemp:checked {background:#fff0e5; color:#b54e07;}\n"
"QPushButton#mainHum:checked {background:#dceeff; color:#0967b8;}\n"
"QComboBox#tempMode,QComboBox#humMode {padding:0 15px 0 7px; border:1px solid transparent; border-radius:12px; font-size:13px; font-weight:bold; background:#e5f7f1; color:#007666;}\n"
"QComboBox#tempMode::drop-down,QComboBox"
                        "#humMode::drop-down {width:22px;}\n"
"QComboBox#tempMode:hover,QComboBox#humMode:hover,QComboBox#tempMode:focus,QComboBox#humMode:focus {border:1px solid #3bae9e;}\n"
"", None))
#if QT_CONFIG(accessibility)
        self.schoolLogo.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"HCM-UTE", None))
#endif // QT_CONFIG(accessibility)
        self.sep.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"background:#d9e4ef;", None))
#if QT_CONFIG(accessibility)
        self.roomName.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"T\u00ean ph\u00f2ng", None))
#endif // QT_CONFIG(accessibility)
#if QT_CONFIG(tooltip)
        self.roomName.setToolTip(QCoreApplication.translate("NhaThongMinh", u"B\u1ea5m \u0111\u1ec3 \u0111\u1ed5i t\u00ean ph\u00f2ng", None))
#endif // QT_CONFIG(tooltip)
        self.roomName.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QLineEdit#roomName {font-size:20px; font-weight:bold; background:transparent; padding:0 6px; border:1px solid transparent; border-radius:8px;} QLineEdit#roomName:hover {background:#f4f7fa;} QLineEdit#roomName:focus {border-color:#3bae9e;}", None))
        self.roomName.setPlaceholderText(QCoreApplication.translate("NhaThongMinh", u"T\u00ean ph\u00f2ng", None))
        self.roomName.setText(QCoreApplication.translate("NhaThongMinh", u"Ph\u00f2ng kh\u00e1ch", None))
        self.previewTag.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#50657d;font-weight:bold;background:#eff3f7;border-radius:12px;padding:4px 10px;", None))
        self.previewTag.setText(QCoreApplication.translate("NhaThongMinh", u"M\u00f4 ph\u1ecfng", None))
        self.today.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:15px;color:#576982;padding-right:8px;", None))
        self.today.setText(QCoreApplication.translate("NhaThongMinh", u"Th\u1ee9 Hai, 28/12/2026", None))
        self.timeVN.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:20px; font-weight:bold; color:#08776a; background:#e8f8f3; border-radius:10px; padding:4px 13px;", None))
#if QT_CONFIG(tooltip)
        self.timeVN.setToolTip(QCoreApplication.translate("NhaThongMinh", u"Gi\u1edd minh h\u1ecda (GMT+7)", None))
#endif // QT_CONFIG(tooltip)
        self.timeVN.setText(QCoreApplication.translate("NhaThongMinh", u"14:30", None))
        self.roomArt.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#roomArt{border:0px; border-image:url(:/assets/phong_khach.png) 0 0 0 0 stretch stretch;}", None))
        self.tempBox.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#tempBox {background:white; border:1px solid #dce4ed;border-radius:17px;}", None))
        self.tempIcon.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"image: url(:/assets/temp.png);", None))
        self.tempTitle.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:16px;color:#101e38;font-weight:bold;", None))
        self.tempTitle.setText(QCoreApplication.translate("NhaThongMinh", u"Nhi\u1ec7t \u0111\u1ed9", None))
        self.tempMode.setItemText(0, QCoreApplication.translate("NhaThongMinh", u"T\u1ef1 \u0111\u1ed9ng", None))
        self.tempMode.setItemText(1, QCoreApplication.translate("NhaThongMinh", u"Th\u1ee7 c\u00f4ng", None))

#if QT_CONFIG(accessibility)
        self.tempMode.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"Ch\u1ebf \u0111\u1ed9 \u0111i\u1ec1u h\u00f2a", None))
#endif // QT_CONFIG(accessibility)
#if QT_CONFIG(tooltip)
        self.tempMode.setToolTip(QCoreApplication.translate("NhaThongMinh", u"Ch\u1ecdn T\u1ef1 \u0111\u1ed9ng ho\u1eb7c Th\u1ee7 c\u00f4ng cho \u0111i\u1ec1u h\u00f2a", None))
#endif // QT_CONFIG(tooltip)
        self.tempReading.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:27px;color:#101e38;font-weight:bold;", None))
        self.tempReading.setText(QCoreApplication.translate("NhaThongMinh", u"28,4 \u00b0C", None))
#if QT_CONFIG(accessibility)
        self.tempTarget.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"Nhi\u1ec7t \u0111\u1ed9 \u0111\u1eb7t", None))
#endif // QT_CONFIG(accessibility)
        self.tempTarget.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QSpinBox {font-size:14px;color:#506680;font-weight:normal;border:none;background:transparent;padding:0px;}", None))
        self.tempTarget.setPrefix(QCoreApplication.translate("NhaThongMinh", u"\u0110\u1eb7t ", None))
        self.tempTarget.setSuffix(QCoreApplication.translate("NhaThongMinh", u" \u00b0C", None))
        self.tempSlider.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QSlider::groove:horizontal {background:#e4e9f0;height:6px;border-radius:3px;}\n"
"QSlider::sub-page:horizontal {background:#ff7928;border-radius:3px;}\n"
"QSlider::handle:horizontal {background:#ff7928;border:2px solid white;width:16px;height:16px;margin:-7px 0;border-radius:10px;}", None))
#if QT_CONFIG(accessibility)
        self.tempSlider.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"M\u1ee5c ti\u00eau nhi\u1ec7t \u0111\u1ed9", None))
#endif // QT_CONFIG(accessibility)
        self.tempState.setText(QCoreApplication.translate("NhaThongMinh", u"\u0110i\u1ec1u h\u00f2a \u0111ang b\u1eadt", None))
        self.tempState.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:12px;color:#007666;", None))
        self.humBox.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#humBox {background:white; border:1px solid #dce4ed;border-radius:17px;}", None))
        self.humIcon.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"image: url(:/assets/hum.png);", None))
        self.humTitle.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:16px;color:#101e38;font-weight:bold;", None))
        self.humTitle.setText(QCoreApplication.translate("NhaThongMinh", u"\u0110\u1ed9 \u1ea9m", None))
        self.humMode.setItemText(0, QCoreApplication.translate("NhaThongMinh", u"T\u1ef1 \u0111\u1ed9ng", None))
        self.humMode.setItemText(1, QCoreApplication.translate("NhaThongMinh", u"Th\u1ee7 c\u00f4ng", None))

#if QT_CONFIG(accessibility)
        self.humMode.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"Ch\u1ebf \u0111\u1ed9 m\u00e1y h\u00fat \u1ea9m", None))
#endif // QT_CONFIG(accessibility)
#if QT_CONFIG(tooltip)
        self.humMode.setToolTip(QCoreApplication.translate("NhaThongMinh", u"Ch\u1ecdn T\u1ef1 \u0111\u1ed9ng ho\u1eb7c Th\u1ee7 c\u00f4ng cho m\u00e1y h\u00fat \u1ea9m", None))
#endif // QT_CONFIG(tooltip)
        self.humReading.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:27px;color:#101e38;font-weight:bold;", None))
        self.humReading.setText(QCoreApplication.translate("NhaThongMinh", u"72 %", None))
#if QT_CONFIG(accessibility)
        self.humTarget.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"\u0110\u1ed9 \u1ea9m \u0111\u1eb7t", None))
#endif // QT_CONFIG(accessibility)
        self.humTarget.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QSpinBox {font-size:14px;color:#506680;font-weight:normal;border:none;background:transparent;padding:0px;}", None))
        self.humTarget.setPrefix(QCoreApplication.translate("NhaThongMinh", u"\u0110\u1eb7t ", None))
        self.humTarget.setSuffix(QCoreApplication.translate("NhaThongMinh", u" %", None))
        self.humSlider.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QSlider::groove:horizontal {background:#e4e9f0;height:6px;border-radius:3px;}\n"
"QSlider::sub-page:horizontal {background:#168cef;border-radius:3px;}\n"
"QSlider::handle:horizontal {background:#168cef;border:2px solid white;width:16px;height:16px;margin:-7px 0;border-radius:10px;}", None))
#if QT_CONFIG(accessibility)
        self.humSlider.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"M\u1ee5c ti\u00eau \u0111\u1ed9 \u1ea9m", None))
#endif // QT_CONFIG(accessibility)
        self.humState.setText(QCoreApplication.translate("NhaThongMinh", u"M\u00e1y h\u00fat \u1ea9m \u0111ang b\u1eadt", None))
        self.humState.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:12px;color:#007666;", None))
        self.outdoor.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#outdoor {background:qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 #e3f2ff,stop:1 #f6fbff); border:1px solid #cde3f6;border-radius:17px;}", None))
        self.locationIcon.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"image: url(:/assets/loc.png);", None))
        self.chooseCity.setItemText(0, QCoreApplication.translate("NhaThongMinh", u"TP.HCM", None))
        self.chooseCity.setItemText(1, QCoreApplication.translate("NhaThongMinh", u"H\u00e0 N\u1ed9i", None))
        self.chooseCity.setItemText(2, QCoreApplication.translate("NhaThongMinh", u"\u0110\u00e0 N\u1eb5ng", None))
        self.chooseCity.setItemText(3, QCoreApplication.translate("NhaThongMinh", u"C\u1ea7n Th\u01a1", None))
        self.chooseCity.setItemText(4, QCoreApplication.translate("NhaThongMinh", u"Hu\u1ebf", None))
        self.chooseCity.setItemText(5, QCoreApplication.translate("NhaThongMinh", u"\u0110\u00e0 L\u1ea1t", None))
        self.chooseCity.setItemText(6, QCoreApplication.translate("NhaThongMinh", u"H\u1ea3i Ph\u00f2ng", None))
        self.chooseCity.setItemText(7, QCoreApplication.translate("NhaThongMinh", u"Nha Trang", None))

#if QT_CONFIG(accessibility)
        self.chooseCity.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"\u0110\u1ecba \u0111i\u1ec3m d\u1ef1 b\u00e1o", None))
#endif // QT_CONFIG(accessibility)
#if QT_CONFIG(tooltip)
        self.chooseCity.setToolTip(QCoreApplication.translate("NhaThongMinh", u"Ch\u1ecdn th\u00e0nh ph\u1ed1 d\u1ef1 b\u00e1o", None))
#endif // QT_CONFIG(tooltip)
        self.chooseCity.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QComboBox#chooseCity { background:transparent; border-color:transparent; font-size:17px; font-weight:bold; padding-left:2px; padding-right:24px; } QComboBox#chooseCity:hover {background:#ffffff; border-color:#c7e1f8;}", None))
        self.where.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;color:#2d577b;font-weight:normal;", None))
        self.where.setText(QCoreApplication.translate("NhaThongMinh", u"Ngo\u00e0i tr\u1eddi", None))
#if QT_CONFIG(accessibility)
        self.refresh.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"C\u1eadp nh\u1eadt th\u1eddi ti\u1ebft", None))
#endif // QT_CONFIG(accessibility)
#if QT_CONFIG(tooltip)
        self.refresh.setToolTip(QCoreApplication.translate("NhaThongMinh", u"C\u1eadp nh\u1eadt th\u1eddi ti\u1ebft", None))
#endif // QT_CONFIG(tooltip)
        self.refresh.setText("")
        self.conditionIcon.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"image: url(:/assets/wx_clear.png);", None))
        self.outsideTemp.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:36px;color:#183757;font-weight:bold;", None))
        self.outsideTemp.setText(QCoreApplication.translate("NhaThongMinh", u"32 \u00b0C", None))
        self.condition.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:15px;color:#2d577b;font-weight:bold;", None))
        self.condition.setText(QCoreApplication.translate("NhaThongMinh", u"Tr\u1eddi n\u1eafng", None))
        self.outsideHum.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;color:#2d577b;font-weight:normal;", None))
        self.outsideHum.setText(QCoreApplication.translate("NhaThongMinh", u"\u0110\u1ed9 \u1ea9m 65%", None))
        self.hourlyRule.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"background:#ccdfef;", None))
        self.hour0.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#2d577b;font-weight:normal;", None))
        self.hour0.setText(QCoreApplication.translate("NhaThongMinh", u"15:00", None))
        self.symbol0.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"image: url(:/assets/wx_clear.png);", None))
        self.degree0.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:16px;color:#143858;font-weight:bold;", None))
        self.degree0.setText(QCoreApplication.translate("NhaThongMinh", u"32\u00b0", None))
        self.rain0.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#1169a9;font-weight:normal;", None))
        self.rain0.setText(QCoreApplication.translate("NhaThongMinh", u"M\u01b0a 10%", None))
        self.hour1.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#2d577b;font-weight:normal;", None))
        self.hour1.setText(QCoreApplication.translate("NhaThongMinh", u"16:00", None))
        self.symbol1.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"image: url(:/assets/wx_part.png);", None))
        self.degree1.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:16px;color:#143858;font-weight:bold;", None))
        self.degree1.setText(QCoreApplication.translate("NhaThongMinh", u"31\u00b0", None))
        self.rain1.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#1169a9;font-weight:normal;", None))
        self.rain1.setText(QCoreApplication.translate("NhaThongMinh", u"M\u01b0a 10%", None))
        self.hour2.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#2d577b;font-weight:normal;", None))
        self.hour2.setText(QCoreApplication.translate("NhaThongMinh", u"17:00", None))
        self.symbol2.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"image: url(:/assets/wx_cloudy.png);", None))
        self.degree2.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:16px;color:#143858;font-weight:bold;", None))
        self.degree2.setText(QCoreApplication.translate("NhaThongMinh", u"30\u00b0", None))
        self.rain2.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#1169a9;font-weight:normal;", None))
        self.rain2.setText(QCoreApplication.translate("NhaThongMinh", u"M\u01b0a 20%", None))
        self.hour3.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#2d577b;font-weight:normal;", None))
        self.hour3.setText(QCoreApplication.translate("NhaThongMinh", u"18:00", None))
        self.symbol3.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"image: url(:/assets/wx_showers.png);", None))
        self.degree3.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:16px;color:#143858;font-weight:bold;", None))
        self.degree3.setText(QCoreApplication.translate("NhaThongMinh", u"29\u00b0", None))
        self.rain3.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#1169a9;font-weight:normal;", None))
        self.rain3.setText(QCoreApplication.translate("NhaThongMinh", u"M\u01b0a 40%", None))
        self.hour4.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#2d577b;font-weight:normal;", None))
        self.hour4.setText(QCoreApplication.translate("NhaThongMinh", u"19:00", None))
        self.symbol4.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"image: url(:/assets/wx_partnight.png);", None))
        self.degree4.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:16px;color:#143858;font-weight:bold;", None))
        self.degree4.setText(QCoreApplication.translate("NhaThongMinh", u"28\u00b0", None))
        self.rain4.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#1169a9;font-weight:normal;", None))
        self.rain4.setText(QCoreApplication.translate("NhaThongMinh", u"M\u01b0a 5%", None))
        self.weatherPlaceholder.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"image: url(:/assets/wx_part.png);", None))
        self.weatherMessage.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:16px;color:#2d577b;font-weight:bold;", None))
        self.weatherMessage.setText(QCoreApplication.translate("NhaThongMinh", u"\u0110ang t\u1ea3i d\u1ef1 b\u00e1o\u2026", None))
        self.weatherHint.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#2d577b;font-weight:normal;", None))
        self.weatherHint.setText("")
        self.attribution.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:12px;color:#2d577b;font-weight:normal;", None))
        self.attribution.setText(QCoreApplication.translate("NhaThongMinh", u"D\u1ef1 b\u00e1o m\u1eabu", None))
        self.wxStamp.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:12px;color:#2d577b;font-weight:normal;", None))
        self.wxStamp.setText(QCoreApplication.translate("NhaThongMinh", u"14:30  \u00b7  28/12  (GMT+7)", None))
        self.chartCard.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#chartCard {background:white; border:1px solid #dce4ed;border-radius:17px;}", None))
        self.plotTitle.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:18px;color:#101e38;font-weight:bold;", None))
        self.plotTitle.setText(QCoreApplication.translate("NhaThongMinh", u"Bi\u1ec3u \u0111\u1ed3", None))
        self.sourceButtons.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#sourceButtons {background:#f1f4f8;border:1px solid #edf1f6;border-radius:17px;}", None))
#if QT_CONFIG(tooltip)
        self.indoorBtn.setToolTip(QCoreApplication.translate("NhaThongMinh", u"S\u1ed1 \u0111o trong ph\u00f2ng m\u00f4 ph\u1ecfng", None))
#endif // QT_CONFIG(tooltip)
        self.indoorBtn.setText(QCoreApplication.translate("NhaThongMinh", u"Trong ph\u00f2ng", None))
#if QT_CONFIG(tooltip)
        self.outdoorBtn.setToolTip(QCoreApplication.translate("NhaThongMinh", u"S\u1ed1 \u0111o ngo\u00e0i tr\u1eddi m\u00f4 ph\u1ecfng", None))
#endif // QT_CONFIG(tooltip)
        self.outdoorBtn.setText(QCoreApplication.translate("NhaThongMinh", u"Ngo\u00e0i tr\u1eddi", None))
        self.segments.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#segments {background:#f1f4f8; border:1px solid #edf1f6;border-radius:17px;}", None))
        self.mainTemp.setText(QCoreApplication.translate("NhaThongMinh", u"Nhi\u1ec7t \u0111\u1ed9", None))
        self.mainHum.setText(QCoreApplication.translate("NhaThongMinh", u"\u0110\u1ed9 \u1ea9m", None))
        self.mainRange.setItemText(0, QCoreApplication.translate("NhaThongMinh", u"5 ph\u00fat", None))
        self.mainRange.setItemText(1, QCoreApplication.translate("NhaThongMinh", u"15 ph\u00fat", None))
        self.mainRange.setItemText(2, QCoreApplication.translate("NhaThongMinh", u"1 gi\u1edd", None))

#if QT_CONFIG(accessibility)
        self.mainRange.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"Kho\u1ea3ng th\u1eddi gian", None))
#endif // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
        self.plotLine.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"Bi\u1ec3u \u0111\u1ed3 theo th\u1eddi gian", None))
#endif // QT_CONFIG(accessibility)
        self.plotHint.setText(QCoreApplication.translate("NhaThongMinh", u"Ch\u1ea1y main.py \u0111\u1ec3 xem bi\u1ec3u \u0111\u1ed3 PyQtGraph", None))
        self.plotHint.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"color:#526980; background:#f7fafc; border:1px dashed #cddae8; border-radius:8px; font-size:14px;", None))
        self.mainColor.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;color:#ff7928;font-weight:bold;", None))
        self.mainColor.setText(QCoreApplication.translate("NhaThongMinh", u"\u2501\u2501", None))
        self.mainLegendText.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#576982;font-weight:normal;", None))
        self.mainLegendText.setText(QCoreApplication.translate("NhaThongMinh", u"Trong ph\u00f2ng \u00b7 M\u00f4 ph\u1ecfng", None))
        self.mainDash.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:16px;color:#8291a6;font-weight:bold;", None))
        self.mainDash.setText(QCoreApplication.translate("NhaThongMinh", u"   \u2504\u2504", None))
        self.mainDashLabel.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#576982;font-weight:normal;", None))
        self.mainDashLabel.setText(QCoreApplication.translate("NhaThongMinh", u"M\u1ee5c ti\u00eau 26 \u00b0C", None))
        self.rangeSummary.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#395370;font-weight:bold;", None))
        self.rangeSummary.setText(QCoreApplication.translate("NhaThongMinh", u"Th\u1ea5p 27,4 \u00b0C   \u00b7   Cao 29,5 \u00b0C", None))
        self.quickTitle.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:19px;color:#101e38;font-weight:bold;", None))
        self.quickTitle.setText(QCoreApplication.translate("NhaThongMinh", u"Thi\u1ebft b\u1ecb", None))
        self.count.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;color:#576982;font-weight:normal;", None))
        self.count.setText(QCoreApplication.translate("NhaThongMinh", u"4 \u0111ang b\u1eadt", None))
        self.acQuickCard.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#acQuickCard {background:white; border:1px solid #dce4ed;border-radius:17px;}", None))
        self.acArt.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#acArt{border:0px; border-image:url(:/assets/dieu_hoa.png) 0 0 0 0 stretch stretch;}", None))
        self.acLabel.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;color:#101e38;font-weight:bold;", None))
        self.acLabel.setText(QCoreApplication.translate("NhaThongMinh", u"\u0110i\u1ec1u h\u00f2a", None))
#if QT_CONFIG(accessibility)
        self.acSwitch.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"\u0110i\u1ec1u h\u00f2a", None))
#endif // QT_CONFIG(accessibility)
        self.fanQuickCard.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#fanQuickCard {background:white; border:1px solid #dce4ed;border-radius:17px;}", None))
        self.fanArt.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#fanArt{border:0px; border-image:url(:/assets/quat.png) 0 0 0 0 stretch stretch;}", None))
        self.fanLabel.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;color:#101e38;font-weight:bold;", None))
        self.fanLabel.setText(QCoreApplication.translate("NhaThongMinh", u"Qu\u1ea1t", None))
#if QT_CONFIG(accessibility)
        self.fanSwitch.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"Qu\u1ea1t", None))
#endif // QT_CONFIG(accessibility)
        self.lightQuickCard.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#lightQuickCard {background:white; border:1px solid #dce4ed;border-radius:17px;}", None))
        self.lightArt.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#lightArt{border:0px; border-image:url(:/assets/den.png) 0 0 0 0 stretch stretch;}", None))
        self.lightLabel.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;color:#101e38;font-weight:bold;", None))
        self.lightLabel.setText(QCoreApplication.translate("NhaThongMinh", u"\u0110\u00e8n", None))
#if QT_CONFIG(accessibility)
        self.lightSwitch.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"\u0110\u00e8n", None))
#endif // QT_CONFIG(accessibility)
        self.dryQuickCard.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#dryQuickCard {background:white; border:1px solid #dce4ed;border-radius:17px;}", None))
        self.dryArt.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#dryArt{border:0px; border-image:url(:/assets/may_hut_am.png) 0 0 0 0 stretch stretch;}", None))
        self.dryLabel.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;color:#101e38;font-weight:bold;", None))
        self.dryLabel.setText(QCoreApplication.translate("NhaThongMinh", u"M\u00e1y h\u00fat \u1ea9m", None))
#if QT_CONFIG(accessibility)
        self.drySwitch.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"M\u00e1y h\u00fat \u1ea9m", None))
#endif // QT_CONFIG(accessibility)
        self.aiCard.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"QFrame#aiCard {background:qlineargradient(x1:0,y1:0,x2:0,y2:1,stop:0 #f1eeff,stop:1 #fbfaff); border:1px solid #dcd6f5;border-radius:17px;}", None))
        self.spark.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"image: url(:/assets/ai_purple.png);", None))
        self.aiTitle.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:20px;color:#101e38;font-weight:bold;", None))
        self.aiTitle.setText(QCoreApplication.translate("NhaThongMinh", u"Tr\u1ee3 l\u00fd AI", None))
#if QT_CONFIG(accessibility)
        self.aiSettings.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"Thi\u1ebft l\u1eadp AI", None))
#endif // QT_CONFIG(accessibility)
#if QT_CONFIG(tooltip)
        self.aiSettings.setToolTip(QCoreApplication.translate("NhaThongMinh", u"Thi\u1ebft l\u1eadp AI", None))
#endif // QT_CONFIG(tooltip)
        self.aiSettings.setText("")
#if QT_CONFIG(tooltip)
        self.newChat.setToolTip(QCoreApplication.translate("NhaThongMinh", u"Cu\u1ed9c tr\u00f2 chuy\u1ec7n m\u1edbi", None))
#endif // QT_CONFIG(tooltip)
        self.newChat.setText("")
        self.modelStatus.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:13px;color:#6242b8;font-weight:bold;", None))
        self.modelStatus.setText(QCoreApplication.translate("NhaThongMinh", u"Gemini  \u00b7  Ch\u01b0a k\u1ebft n\u1ed1i", None))
        self.chatRule.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"background:#e2ddf5;", None))
        self.welcomeTitle.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:18px;color:#271c4a;font-weight:bold;", None))
        self.welcomeTitle.setText(QCoreApplication.translate("NhaThongMinh", u"So s\u00e1nh nhanh", None))
        self.welcomeHint.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:15px;color:#595575;font-weight:normal;", None))
        self.welcomeHint.setText(QCoreApplication.translate("NhaThongMinh", u"Trong ph\u00f2ng m\u00e1t h\u01a1n ngo\u00e0i tr\u1eddi 3,6 \u00b0C. \u0110\u1ed9 \u1ea9m cao h\u01a1n m\u1ee9c \u0111\u1eb7t 12 \u0111i\u1ec3m ph\u1ea7n tr\u0103m.", None))
        self.suggest0.setText(QCoreApplication.translate("NhaThongMinh", u"B\u00e2y gi\u1edd c\u00f3 n\u00ean m\u1edf c\u1eeda s\u1ed5?", None))
        self.suggest1.setText(QCoreApplication.translate("NhaThongMinh", u"V\u00e0i gi\u1edd t\u1edbi c\u00f3 d\u1ec5 m\u01b0a kh\u00f4ng?", None))
        self.question.setPlaceholderText(QCoreApplication.translate("NhaThongMinh", u"H\u1ecfi tr\u1ee3 l\u00fd AI\u2026", None))
        self.question.setText("")
        self.question.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"background:white; border:1px solid #d4cbed;border-radius:12px;padding:0 12px;font-size:15px;", None))
#if QT_CONFIG(accessibility)
        self.send.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"G\u1eedi c\u00e2u h\u1ecfi", None))
#endif // QT_CONFIG(accessibility)
#if QT_CONFIG(tooltip)
        self.send.setToolTip(QCoreApplication.translate("NhaThongMinh", u"G\u1eedi c\u00e2u h\u1ecfi", None))
#endif // QT_CONFIG(tooltip)
        self.send.setText("")
        self.chooseProvider.setItemText(0, QCoreApplication.translate("NhaThongMinh", u"Google Gemini  \u00b7  Tr\u1ef1c tuy\u1ebfn", None))
        self.chooseProvider.setItemText(1, QCoreApplication.translate("NhaThongMinh", u"Ollama  \u00b7  Tr\u00ean m\u00e1y t\u00ednh", None))

#if QT_CONFIG(tooltip)
        self.chooseProvider.setToolTip(QCoreApplication.translate("NhaThongMinh", u"\u0110\u1ed5i d\u1ecbch v\u1ee5 s\u1ebd x\u00f3a cu\u1ed9c tr\u00f2 chuy\u1ec7n hi\u1ec7n t\u1ea1i.", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(accessibility)
        self.chooseProvider.setAccessibleName(QCoreApplication.translate("NhaThongMinh", u"D\u1ecbch v\u1ee5 AI", None))
#endif // QT_CONFIG(accessibility)
        self.keyLabel.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;color:#576982;font-weight:bold;", None))
        self.keyLabel.setText(QCoreApplication.translate("NhaThongMinh", u"Kh\u00f3a API Gemini", None))
        self.keyLink.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;", None))
        self.keyLink.setText(QCoreApplication.translate("NhaThongMinh", u"Google AI Studio", None))
        self.geminiKey.setPlaceholderText(QCoreApplication.translate("NhaThongMinh", u"Kh\u00f3a API (b\u1ea3n xem tr\u01b0\u1edbc)", None))
        self.geminiInfo.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;color:#576982;", None))
        self.geminiInfo.setText(QCoreApplication.translate("NhaThongMinh", u"B\u1ea1n \u0111ang xem giao di\u1ec7n m\u1eabu. Ch\u1ee9c n\u0103ng g\u1eedi c\u00e2u h\u1ecfi v\u00e0 ki\u1ec3m tra k\u1ebft n\u1ed1i ch\u01b0a ho\u1ea1t \u0111\u1ed9ng.", None))
        self.chooseModelLabel.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;color:#576982;font-weight:bold;", None))
        self.chooseModelLabel.setText(QCoreApplication.translate("NhaThongMinh", u"M\u00f4 h\u00ecnh tr\u00ean m\u00e1y", None))
        self.chooseModel.setItemText(0, QCoreApplication.translate("NhaThongMinh", u"Qwen3 4B", None))
        self.chooseModel.setItemText(1, QCoreApplication.translate("NhaThongMinh", u"Qwen3 1.7B", None))

        self.guide.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;color:#576982;", None))
        self.guide.setText(QCoreApplication.translate("NhaThongMinh", u"Ch\u1ecdn m\u00f4 h\u00ecnh Ollama \u0111\u00e3 c\u00e0i tr\u00ean m\u00e1y \u0111\u1ec3 s\u1eed d\u1ee5ng tr\u1ee3 l\u00fd ngo\u1ea1i tuy\u1ebfn.", None))
        self.setupStatus.setStyleSheet(QCoreApplication.translate("NhaThongMinh", u"font-size:14px;color:#047e70;font-weight:bold;", None))
        self.setupStatus.setText(QCoreApplication.translate("NhaThongMinh", u"Ch\u01b0a k\u1ebft n\u1ed1i d\u1ecbch v\u1ee5 AI.", None))
        self.check.setText(QCoreApplication.translate("NhaThongMinh", u"Ki\u1ec3m tra k\u1ebft n\u1ed1i", None))
        self.doneSetup.setText(QCoreApplication.translate("NhaThongMinh", u"V\u1ec1 tr\u00f2 chuy\u1ec7n", None))
    # retranslateUi

