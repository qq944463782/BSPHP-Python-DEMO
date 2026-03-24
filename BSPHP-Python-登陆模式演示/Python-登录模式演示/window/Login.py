# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Login.ui'
##
## Created by: Qt User Interface Compiler version 6.8.0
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame,
    QGridLayout, QGroupBox, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QSpacerItem, QTabWidget, QTextEdit, QVBoxLayout,
    QWidget)

class Ui_LoginWindow(object):
    def setupUi(self, LoginWindow):
        if not LoginWindow.objectName():
            LoginWindow.setObjectName(u"LoginWindow")
        LoginWindow.resize(550, 427)
        self.centralwidget = QWidget(LoginWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setMinimumSize(QSize(0, 100))
        self.verticalLayout_8 = QVBoxLayout(self.groupBox)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.label_notice = QLabel(self.groupBox)
        self.label_notice.setObjectName(u"label_notice")
        self.label_notice.setTextFormat(Qt.TextFormat.PlainText)
        self.label_notice.setScaledContents(False)
        self.label_notice.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.label_notice.setWordWrap(False)
        self.label_notice.setTextInteractionFlags(Qt.TextInteractionFlag.LinksAccessibleByMouse)

        self.verticalLayout_8.addWidget(self.label_notice)


        self.verticalLayout.addWidget(self.groupBox)

        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tab_login = QWidget()
        self.tab_login.setObjectName(u"tab_login")
        self.gridLayout_2 = QGridLayout(self.tab_login)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_2 = QLabel(self.tab_login)
        self.label_2.setObjectName(u"label_2")
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.label_2.setFont(font)

        self.horizontalLayout_2.addWidget(self.label_2)

        self.lineEdit_login_pass = QLineEdit(self.tab_login)
        self.lineEdit_login_pass.setObjectName(u"lineEdit_login_pass")
        self.lineEdit_login_pass.setFont(font)

        self.horizontalLayout_2.addWidget(self.lineEdit_login_pass)


        self.gridLayout_2.addLayout(self.horizontalLayout_2, 2, 1, 1, 1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(10)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label = QLabel(self.tab_login)
        self.label.setObjectName(u"label")
        self.label.setFont(font)

        self.horizontalLayout.addWidget(self.label)

        self.lineEdit_login_user = QLineEdit(self.tab_login)
        self.lineEdit_login_user.setObjectName(u"lineEdit_login_user")
        self.lineEdit_login_user.setFont(font)

        self.horizontalLayout.addWidget(self.lineEdit_login_user)


        self.gridLayout_2.addLayout(self.horizontalLayout, 1, 1, 1, 1)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_4, 2, 2, 1, 1)

        self.frame_login_code = QFrame(self.tab_login)
        self.frame_login_code.setObjectName(u"frame_login_code")
        self.frame_login_code.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_login_code.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_28 = QHBoxLayout(self.frame_login_code)
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.horizontalLayout_28.setContentsMargins(0, 0, 0, 0)
        self.label_39 = QLabel(self.frame_login_code)
        self.label_39.setObjectName(u"label_39")
        self.label_39.setFont(font)

        self.horizontalLayout_28.addWidget(self.label_39)

        self.lineEdit_login_code = QLineEdit(self.frame_login_code)
        self.lineEdit_login_code.setObjectName(u"lineEdit_login_code")
        self.lineEdit_login_code.setFont(font)

        self.horizontalLayout_28.addWidget(self.lineEdit_login_code)

        self.label_login_code = QLabel(self.frame_login_code)
        self.label_login_code.setObjectName(u"label_login_code")
        self.label_login_code.setMinimumSize(QSize(60, 0))
        self.label_login_code.setMaximumSize(QSize(80, 30))
        self.label_login_code.setFont(font)
        self.label_login_code.setScaledContents(True)

        self.horizontalLayout_28.addWidget(self.label_login_code)


        self.gridLayout_2.addWidget(self.frame_login_code, 3, 1, 1, 1)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.button_test_connect = QPushButton(self.tab_login)
        self.button_test_connect.setObjectName(u"button_test_connect")
        self.button_test_connect.setFont(font)

        self.horizontalLayout_4.addWidget(self.button_test_connect)

        self.button_check_version = QPushButton(self.tab_login)
        self.button_check_version.setObjectName(u"button_check_version")
        self.button_check_version.setFont(font)

        self.horizontalLayout_4.addWidget(self.button_check_version)

        self.button_login = QPushButton(self.tab_login)
        self.button_login.setObjectName(u"button_login")
        self.button_login.setFont(font)

        self.horizontalLayout_4.addWidget(self.button_login)


        self.gridLayout_2.addLayout(self.horizontalLayout_4, 4, 1, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_2.addItem(self.verticalSpacer, 0, 1, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_3, 2, 0, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_2.addItem(self.verticalSpacer_2, 5, 1, 1, 1)

        self.tabWidget.addTab(self.tab_login, "")
        self.tab_reg = QWidget()
        self.tab_reg.setObjectName(u"tab_reg")
        self.gridLayout_3 = QGridLayout(self.tab_reg)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_6 = QLabel(self.tab_reg)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setFont(font)

        self.horizontalLayout_6.addWidget(self.label_6)

        self.lineEdit_reg_pass = QLineEdit(self.tab_reg)
        self.lineEdit_reg_pass.setObjectName(u"lineEdit_reg_pass")

        self.horizontalLayout_6.addWidget(self.lineEdit_reg_pass)


        self.gridLayout_3.addLayout(self.horizontalLayout_6, 2, 0, 1, 1)

        self.pushButton = QPushButton(self.tab_reg)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setMinimumSize(QSize(0, 35))
        self.pushButton.setFont(font)

        self.gridLayout_3.addWidget(self.pushButton, 7, 1, 1, 1)

        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.label_11 = QLabel(self.tab_reg)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setFont(font)

        self.horizontalLayout_11.addWidget(self.label_11)

        self.lineEdit_reg_email = QLineEdit(self.tab_reg)
        self.lineEdit_reg_email.setObjectName(u"lineEdit_reg_email")

        self.horizontalLayout_11.addWidget(self.lineEdit_reg_email)


        self.gridLayout_3.addLayout(self.horizontalLayout_11, 2, 1, 1, 2)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.label_9 = QLabel(self.tab_reg)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setFont(font)

        self.horizontalLayout_9.addWidget(self.label_9)

        self.lineEdit__reg_daan = QLineEdit(self.tab_reg)
        self.lineEdit__reg_daan.setObjectName(u"lineEdit__reg_daan")

        self.horizontalLayout_9.addWidget(self.lineEdit__reg_daan)


        self.gridLayout_3.addLayout(self.horizontalLayout_9, 7, 0, 1, 1)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_7 = QLabel(self.tab_reg)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setFont(font)

        self.horizontalLayout_7.addWidget(self.label_7)

        self.lineEdit_reg_passd = QLineEdit(self.tab_reg)
        self.lineEdit_reg_passd.setObjectName(u"lineEdit_reg_passd")

        self.horizontalLayout_7.addWidget(self.lineEdit_reg_passd)


        self.gridLayout_3.addLayout(self.horizontalLayout_7, 3, 0, 1, 1)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_8 = QLabel(self.tab_reg)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setFont(font)

        self.horizontalLayout_8.addWidget(self.label_8)

        self.comboBox_reg_wenti = QComboBox(self.tab_reg)
        self.comboBox_reg_wenti.addItem("")
        self.comboBox_reg_wenti.addItem("")
        self.comboBox_reg_wenti.addItem("")
        self.comboBox_reg_wenti.addItem("")
        self.comboBox_reg_wenti.addItem("")
        self.comboBox_reg_wenti.addItem("")
        self.comboBox_reg_wenti.addItem("")
        self.comboBox_reg_wenti.setObjectName(u"comboBox_reg_wenti")
        self.comboBox_reg_wenti.setFont(font)

        self.horizontalLayout_8.addWidget(self.comboBox_reg_wenti)


        self.gridLayout_3.addLayout(self.horizontalLayout_8, 5, 0, 1, 1)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_5 = QLabel(self.tab_reg)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setFont(font)

        self.horizontalLayout_5.addWidget(self.label_5)

        self.lineEdit_reg_user = QLineEdit(self.tab_reg)
        self.lineEdit_reg_user.setObjectName(u"lineEdit_reg_user")

        self.horizontalLayout_5.addWidget(self.lineEdit_reg_user)


        self.gridLayout_3.addLayout(self.horizontalLayout_5, 0, 0, 1, 1)

        self.frame_reg_code = QFrame(self.tab_reg)
        self.frame_reg_code.setObjectName(u"frame_reg_code")
        self.horizontalLayout_13 = QHBoxLayout(self.frame_reg_code)
        self.horizontalLayout_13.setSpacing(7)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.label_13 = QLabel(self.frame_reg_code)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setFont(font)

        self.horizontalLayout_13.addWidget(self.label_13)

        self.lineEdit_reg_code = QLineEdit(self.frame_reg_code)
        self.lineEdit_reg_code.setObjectName(u"lineEdit_reg_code")

        self.horizontalLayout_13.addWidget(self.lineEdit_reg_code)

        self.label_reg_code = QLabel(self.frame_reg_code)
        self.label_reg_code.setObjectName(u"label_reg_code")
        self.label_reg_code.setMaximumSize(QSize(80, 30))

        self.horizontalLayout_13.addWidget(self.label_reg_code)


        self.gridLayout_3.addWidget(self.frame_reg_code, 5, 1, 1, 1)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.label_12 = QLabel(self.tab_reg)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setFont(font)

        self.horizontalLayout_12.addWidget(self.label_12)

        self.lineEdit_reg_phone = QLineEdit(self.tab_reg)
        self.lineEdit_reg_phone.setObjectName(u"lineEdit_reg_phone")

        self.horizontalLayout_12.addWidget(self.lineEdit_reg_phone)


        self.gridLayout_3.addLayout(self.horizontalLayout_12, 3, 1, 1, 1)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_10 = QLabel(self.tab_reg)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setFont(font)

        self.horizontalLayout_10.addWidget(self.label_10)

        self.lineEdit__reg_qq = QLineEdit(self.tab_reg)
        self.lineEdit__reg_qq.setObjectName(u"lineEdit__reg_qq")

        self.horizontalLayout_10.addWidget(self.lineEdit__reg_qq)


        self.gridLayout_3.addLayout(self.horizontalLayout_10, 0, 1, 1, 1)

        self.tabWidget.addTab(self.tab_reg, "")
        self.tab_unbind = QWidget()
        self.tab_unbind.setObjectName(u"tab_unbind")
        self.gridLayout = QGridLayout(self.tab_unbind)
        self.gridLayout.setObjectName(u"gridLayout")
        self.pushButton_5 = QPushButton(self.tab_unbind)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.pushButton_5.setMinimumSize(QSize(0, 40))
        self.pushButton_5.setFont(font)

        self.gridLayout.addWidget(self.pushButton_5, 2, 1, 1, 1)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer, 1, 0, 1, 1)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.label_14 = QLabel(self.tab_unbind)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setFont(font)

        self.horizontalLayout_15.addWidget(self.label_14)

        self.lineEdit__unbind_user = QLineEdit(self.tab_unbind)
        self.lineEdit__unbind_user.setObjectName(u"lineEdit__unbind_user")

        self.horizontalLayout_15.addWidget(self.lineEdit__unbind_user)


        self.verticalLayout_5.addLayout(self.horizontalLayout_15)

        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.label_15 = QLabel(self.tab_unbind)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setFont(font)

        self.horizontalLayout_16.addWidget(self.label_15)

        self.lineEdit_unbind_pass = QLineEdit(self.tab_unbind)
        self.lineEdit_unbind_pass.setObjectName(u"lineEdit_unbind_pass")

        self.horizontalLayout_16.addWidget(self.lineEdit_unbind_pass)


        self.verticalLayout_5.addLayout(self.horizontalLayout_16)


        self.gridLayout.addLayout(self.verticalLayout_5, 1, 1, 1, 1)

        self.verticalSpacer_7 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer_7, 0, 1, 1, 1)

        self.verticalSpacer_9 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout.addItem(self.verticalSpacer_9, 3, 1, 1, 1)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.gridLayout.addItem(self.horizontalSpacer_2, 1, 2, 1, 1)

        self.tabWidget.addTab(self.tab_unbind, "")
        self.tab_pay = QWidget()
        self.tab_pay.setObjectName(u"tab_pay")
        self.verticalLayout_13 = QVBoxLayout(self.tab_pay)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_6 = QVBoxLayout()
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.label_16 = QLabel(self.tab_pay)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setFont(font)

        self.horizontalLayout_17.addWidget(self.label_16)

        self.lineEdit_pay_user = QLineEdit(self.tab_pay)
        self.lineEdit_pay_user.setObjectName(u"lineEdit_pay_user")

        self.horizontalLayout_17.addWidget(self.lineEdit_pay_user)


        self.verticalLayout_6.addLayout(self.horizontalLayout_17)

        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_17 = QLabel(self.tab_pay)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setFont(font)

        self.horizontalLayout_18.addWidget(self.label_17)

        self.lineEdit_pay_pass = QLineEdit(self.tab_pay)
        self.lineEdit_pay_pass.setObjectName(u"lineEdit_pay_pass")

        self.horizontalLayout_18.addWidget(self.lineEdit_pay_pass)

        self.checkBox_pay_pass = QCheckBox(self.tab_pay)
        self.checkBox_pay_pass.setObjectName(u"checkBox_pay_pass")
        self.checkBox_pay_pass.setFont(font)

        self.horizontalLayout_18.addWidget(self.checkBox_pay_pass)


        self.verticalLayout_6.addLayout(self.horizontalLayout_18)

        self.horizontalLayout_19 = QHBoxLayout()
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.label_18 = QLabel(self.tab_pay)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setFont(font)

        self.horizontalLayout_19.addWidget(self.label_18)

        self.lineEdit_pay_card = QLineEdit(self.tab_pay)
        self.lineEdit_pay_card.setObjectName(u"lineEdit_pay_card")

        self.horizontalLayout_19.addWidget(self.lineEdit_pay_card)


        self.verticalLayout_6.addLayout(self.horizontalLayout_19)

        self.horizontalLayout_20 = QHBoxLayout()
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.label_19 = QLabel(self.tab_pay)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setFont(font)

        self.horizontalLayout_20.addWidget(self.label_19)

        self.lineEdit_pay_cardpass = QLineEdit(self.tab_pay)
        self.lineEdit_pay_cardpass.setObjectName(u"lineEdit_pay_cardpass")

        self.horizontalLayout_20.addWidget(self.lineEdit_pay_cardpass)


        self.verticalLayout_6.addLayout(self.horizontalLayout_20)


        self.verticalLayout_13.addLayout(self.verticalLayout_6)

        self.pushButton_6 = QPushButton(self.tab_pay)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setMinimumSize(QSize(0, 40))
        self.pushButton_6.setFont(font)

        self.verticalLayout_13.addWidget(self.pushButton_6)

        self.tabWidget.addTab(self.tab_pay, "")
        self.tab_back = QWidget()
        self.tab_back.setObjectName(u"tab_back")
        self.verticalLayout_3 = QVBoxLayout(self.tab_back)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_21 = QHBoxLayout()
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.label_20 = QLabel(self.tab_back)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setFont(font)

        self.horizontalLayout_21.addWidget(self.label_20)

        self.lineEdit_back_user = QLineEdit(self.tab_back)
        self.lineEdit_back_user.setObjectName(u"lineEdit_back_user")

        self.horizontalLayout_21.addWidget(self.lineEdit_back_user)


        self.verticalLayout_3.addLayout(self.horizontalLayout_21)

        self.horizontalLayout_22 = QHBoxLayout()
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.label_21 = QLabel(self.tab_back)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setFont(font)

        self.horizontalLayout_22.addWidget(self.label_21)

        self.lineEdit__back_pass = QLineEdit(self.tab_back)
        self.lineEdit__back_pass.setObjectName(u"lineEdit__back_pass")

        self.horizontalLayout_22.addWidget(self.lineEdit__back_pass)


        self.verticalLayout_3.addLayout(self.horizontalLayout_22)

        self.horizontalLayout_23 = QHBoxLayout()
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.label_22 = QLabel(self.tab_back)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setFont(font)

        self.horizontalLayout_23.addWidget(self.label_22)

        self.lineEdit_back_passd = QLineEdit(self.tab_back)
        self.lineEdit_back_passd.setObjectName(u"lineEdit_back_passd")

        self.horizontalLayout_23.addWidget(self.lineEdit_back_passd)


        self.verticalLayout_3.addLayout(self.horizontalLayout_23)

        self.horizontalLayout_27 = QHBoxLayout()
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.horizontalLayout_24 = QHBoxLayout()
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.label_23 = QLabel(self.tab_back)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setFont(font)

        self.horizontalLayout_24.addWidget(self.label_23)

        self.comboBox_back_wenti = QComboBox(self.tab_back)
        self.comboBox_back_wenti.addItem("")
        self.comboBox_back_wenti.addItem("")
        self.comboBox_back_wenti.addItem("")
        self.comboBox_back_wenti.addItem("")
        self.comboBox_back_wenti.addItem("")
        self.comboBox_back_wenti.addItem("")
        self.comboBox_back_wenti.addItem("")
        self.comboBox_back_wenti.setObjectName(u"comboBox_back_wenti")
        self.comboBox_back_wenti.setMaximumSize(QSize(150, 16777215))
        self.comboBox_back_wenti.setFont(font)

        self.horizontalLayout_24.addWidget(self.comboBox_back_wenti)


        self.horizontalLayout_27.addLayout(self.horizontalLayout_24)

        self.horizontalLayout_25 = QHBoxLayout()
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.label_24 = QLabel(self.tab_back)
        self.label_24.setObjectName(u"label_24")
        self.label_24.setFont(font)

        self.horizontalLayout_25.addWidget(self.label_24)

        self.lineEdit_back_daan = QLineEdit(self.tab_back)
        self.lineEdit_back_daan.setObjectName(u"lineEdit_back_daan")

        self.horizontalLayout_25.addWidget(self.lineEdit_back_daan)


        self.horizontalLayout_27.addLayout(self.horizontalLayout_25)


        self.verticalLayout_3.addLayout(self.horizontalLayout_27)

        self.frame_forgot_code = QFrame(self.tab_back)
        self.frame_forgot_code.setObjectName(u"frame_forgot_code")
        self.horizontalLayout_26 = QHBoxLayout(self.frame_forgot_code)
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.horizontalLayout_26.setContentsMargins(0, 0, 0, 0)
        self.label_25 = QLabel(self.frame_forgot_code)
        self.label_25.setObjectName(u"label_25")
        self.label_25.setFont(font)

        self.horizontalLayout_26.addWidget(self.label_25)

        self.lineEdit_back_code = QLineEdit(self.frame_forgot_code)
        self.lineEdit_back_code.setObjectName(u"lineEdit_back_code")

        self.horizontalLayout_26.addWidget(self.lineEdit_back_code)

        self.label_back_code = QLabel(self.frame_forgot_code)
        self.label_back_code.setObjectName(u"label_back_code")
        self.label_back_code.setMaximumSize(QSize(80, 30))

        self.horizontalLayout_26.addWidget(self.label_back_code)


        self.verticalLayout_3.addWidget(self.frame_forgot_code)

        self.pushButton_7 = QPushButton(self.tab_back)
        self.pushButton_7.setObjectName(u"pushButton_7")
        self.pushButton_7.setMinimumSize(QSize(150, 40))
        self.pushButton_7.setFont(font)

        self.verticalLayout_3.addWidget(self.pushButton_7)

        self.tabWidget.addTab(self.tab_back, "")
        self.tab_edit = QWidget()
        self.tab_edit.setObjectName(u"tab_edit")
        self.verticalLayout_11 = QVBoxLayout(self.tab_edit)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_9 = QVBoxLayout()
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.horizontalLayout_30 = QHBoxLayout()
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.label_27 = QLabel(self.tab_edit)
        self.label_27.setObjectName(u"label_27")
        self.label_27.setFont(font)

        self.horizontalLayout_30.addWidget(self.label_27)

        self.lineEdit_edit_user = QLineEdit(self.tab_edit)
        self.lineEdit_edit_user.setObjectName(u"lineEdit_edit_user")

        self.horizontalLayout_30.addWidget(self.lineEdit_edit_user)


        self.verticalLayout_9.addLayout(self.horizontalLayout_30)

        self.horizontalLayout_31 = QHBoxLayout()
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.label_28 = QLabel(self.tab_edit)
        self.label_28.setObjectName(u"label_28")
        self.label_28.setFont(font)

        self.horizontalLayout_31.addWidget(self.label_28)

        self.lineEdit_edit_pass = QLineEdit(self.tab_edit)
        self.lineEdit_edit_pass.setObjectName(u"lineEdit_edit_pass")

        self.horizontalLayout_31.addWidget(self.lineEdit_edit_pass)


        self.verticalLayout_9.addLayout(self.horizontalLayout_31)

        self.horizontalLayout_32 = QHBoxLayout()
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.label_29 = QLabel(self.tab_edit)
        self.label_29.setObjectName(u"label_29")
        self.label_29.setFont(font)

        self.horizontalLayout_32.addWidget(self.label_29)

        self.lineEdit_edit_newpass = QLineEdit(self.tab_edit)
        self.lineEdit_edit_newpass.setObjectName(u"lineEdit_edit_newpass")

        self.horizontalLayout_32.addWidget(self.lineEdit_edit_newpass)


        self.verticalLayout_9.addLayout(self.horizontalLayout_32)

        self.horizontalLayout_33 = QHBoxLayout()
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.label_30 = QLabel(self.tab_edit)
        self.label_30.setObjectName(u"label_30")
        self.label_30.setFont(font)

        self.horizontalLayout_33.addWidget(self.label_30)

        self.lineEdit_edit_newpassd = QLineEdit(self.tab_edit)
        self.lineEdit_edit_newpassd.setObjectName(u"lineEdit_edit_newpassd")

        self.horizontalLayout_33.addWidget(self.lineEdit_edit_newpassd)


        self.verticalLayout_9.addLayout(self.horizontalLayout_33)

        self.frame_edit_code = QFrame(self.tab_edit)
        self.frame_edit_code.setObjectName(u"frame_edit_code")
        self.horizontalLayout_34 = QHBoxLayout(self.frame_edit_code)
        self.horizontalLayout_34.setObjectName(u"horizontalLayout_34")
        self.horizontalLayout_34.setContentsMargins(0, 0, 0, 0)
        self.label_31 = QLabel(self.frame_edit_code)
        self.label_31.setObjectName(u"label_31")
        self.label_31.setFont(font)

        self.horizontalLayout_34.addWidget(self.label_31)

        self.lineEdit_edit_code = QLineEdit(self.frame_edit_code)
        self.lineEdit_edit_code.setObjectName(u"lineEdit_edit_code")

        self.horizontalLayout_34.addWidget(self.lineEdit_edit_code)

        self.label_edit_code = QLabel(self.frame_edit_code)
        self.label_edit_code.setObjectName(u"label_edit_code")
        self.label_edit_code.setMaximumSize(QSize(80, 30))

        self.horizontalLayout_34.addWidget(self.label_edit_code)


        self.verticalLayout_9.addWidget(self.frame_edit_code)


        self.verticalLayout_11.addLayout(self.verticalLayout_9)

        self.pushButton_8 = QPushButton(self.tab_edit)
        self.pushButton_8.setObjectName(u"pushButton_8")
        self.pushButton_8.setMinimumSize(QSize(0, 40))
        self.pushButton_8.setFont(font)

        self.verticalLayout_11.addWidget(self.pushButton_8)

        self.tabWidget.addTab(self.tab_edit, "")
        self.tab_feedback = QWidget()
        self.tab_feedback.setObjectName(u"tab_feedback")
        self.verticalLayout_2 = QVBoxLayout(self.tab_feedback)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.horizontalLayout_42 = QHBoxLayout()
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.horizontalLayout_35 = QHBoxLayout()
        self.horizontalLayout_35.setObjectName(u"horizontalLayout_35")
        self.label_32 = QLabel(self.tab_feedback)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setFont(font)

        self.horizontalLayout_35.addWidget(self.label_32)

        self.lineEdit_feedback_user = QLineEdit(self.tab_feedback)
        self.lineEdit_feedback_user.setObjectName(u"lineEdit_feedback_user")

        self.horizontalLayout_35.addWidget(self.lineEdit_feedback_user)


        self.horizontalLayout_42.addLayout(self.horizontalLayout_35)

        self.horizontalLayout_36 = QHBoxLayout()
        self.horizontalLayout_36.setObjectName(u"horizontalLayout_36")
        self.label_33 = QLabel(self.tab_feedback)
        self.label_33.setObjectName(u"label_33")
        self.label_33.setFont(font)

        self.horizontalLayout_36.addWidget(self.label_33)

        self.lineEdit_feedback_pass = QLineEdit(self.tab_feedback)
        self.lineEdit_feedback_pass.setObjectName(u"lineEdit_feedback_pass")

        self.horizontalLayout_36.addWidget(self.lineEdit_feedback_pass)


        self.horizontalLayout_42.addLayout(self.horizontalLayout_36)


        self.verticalLayout_2.addLayout(self.horizontalLayout_42)

        self.horizontalLayout_37 = QHBoxLayout()
        self.horizontalLayout_37.setObjectName(u"horizontalLayout_37")
        self.label_34 = QLabel(self.tab_feedback)
        self.label_34.setObjectName(u"label_34")
        self.label_34.setFont(font)

        self.horizontalLayout_37.addWidget(self.label_34)

        self.lineEdit_feedback_title = QLineEdit(self.tab_feedback)
        self.lineEdit_feedback_title.setObjectName(u"lineEdit_feedback_title")

        self.horizontalLayout_37.addWidget(self.lineEdit_feedback_title)


        self.verticalLayout_2.addLayout(self.horizontalLayout_37)

        self.horizontalLayout_43 = QHBoxLayout()
        self.horizontalLayout_43.setObjectName(u"horizontalLayout_43")
        self.horizontalLayout_38 = QHBoxLayout()
        self.horizontalLayout_38.setObjectName(u"horizontalLayout_38")
        self.label_35 = QLabel(self.tab_feedback)
        self.label_35.setObjectName(u"label_35")
        self.label_35.setFont(font)

        self.horizontalLayout_38.addWidget(self.label_35)

        self.lineEdit_feedback_info = QLineEdit(self.tab_feedback)
        self.lineEdit_feedback_info.setObjectName(u"lineEdit_feedback_info")

        self.horizontalLayout_38.addWidget(self.lineEdit_feedback_info)


        self.horizontalLayout_43.addLayout(self.horizontalLayout_38)

        self.horizontalLayout_39 = QHBoxLayout()
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.label_36 = QLabel(self.tab_feedback)
        self.label_36.setObjectName(u"label_36")
        self.label_36.setFont(font)

        self.horizontalLayout_39.addWidget(self.label_36)

        self.comboBox_feedback_type = QComboBox(self.tab_feedback)
        self.comboBox_feedback_type.addItem("")
        self.comboBox_feedback_type.addItem("")
        self.comboBox_feedback_type.addItem("")
        self.comboBox_feedback_type.setObjectName(u"comboBox_feedback_type")
        self.comboBox_feedback_type.setFont(font)

        self.horizontalLayout_39.addWidget(self.comboBox_feedback_type)


        self.horizontalLayout_43.addLayout(self.horizontalLayout_39)


        self.verticalLayout_2.addLayout(self.horizontalLayout_43)

        self.horizontalLayout_40 = QHBoxLayout()
        self.horizontalLayout_40.setObjectName(u"horizontalLayout_40")
        self.label_37 = QLabel(self.tab_feedback)
        self.label_37.setObjectName(u"label_37")
        self.label_37.setFont(font)

        self.horizontalLayout_40.addWidget(self.label_37)

        self.textEdit_feedback_content = QTextEdit(self.tab_feedback)
        self.textEdit_feedback_content.setObjectName(u"textEdit_feedback_content")

        self.horizontalLayout_40.addWidget(self.textEdit_feedback_content)


        self.verticalLayout_2.addLayout(self.horizontalLayout_40)

        self.horizontalLayout_44 = QHBoxLayout()
        self.horizontalLayout_44.setObjectName(u"horizontalLayout_44")
        self.frame_feedback_code = QFrame(self.tab_feedback)
        self.frame_feedback_code.setObjectName(u"frame_feedback_code")
        self.horizontalLayout_41 = QHBoxLayout(self.frame_feedback_code)
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")
        self.horizontalLayout_41.setContentsMargins(0, 0, 0, 0)
        self.label_38 = QLabel(self.frame_feedback_code)
        self.label_38.setObjectName(u"label_38")
        self.label_38.setFont(font)

        self.horizontalLayout_41.addWidget(self.label_38)

        self.lineEdit_feedback_code = QLineEdit(self.frame_feedback_code)
        self.lineEdit_feedback_code.setObjectName(u"lineEdit_feedback_code")

        self.horizontalLayout_41.addWidget(self.lineEdit_feedback_code)

        self.label_feedback_code = QLabel(self.frame_feedback_code)
        self.label_feedback_code.setObjectName(u"label_feedback_code")
        self.label_feedback_code.setMaximumSize(QSize(80, 30))

        self.horizontalLayout_41.addWidget(self.label_feedback_code)


        self.horizontalLayout_44.addWidget(self.frame_feedback_code)

        self.pushButton_9 = QPushButton(self.tab_feedback)
        self.pushButton_9.setObjectName(u"pushButton_9")
        self.pushButton_9.setMinimumSize(QSize(0, 40))
        self.pushButton_9.setFont(font)

        self.horizontalLayout_44.addWidget(self.pushButton_9)


        self.verticalLayout_2.addLayout(self.horizontalLayout_44)

        self.tabWidget.addTab(self.tab_feedback, "")

        self.verticalLayout.addWidget(self.tabWidget)

        LoginWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(LoginWindow)
        self.button_test_connect.clicked.connect(LoginWindow.onTestConnect)
        self.button_check_version.clicked.connect(LoginWindow.onCheckVersion)
        self.button_login.clicked.connect(LoginWindow.onLogin)
        self.pushButton.clicked.connect(LoginWindow.onReg)
        self.pushButton_5.clicked.connect(LoginWindow.onUnbind)
        self.pushButton_6.clicked.connect(LoginWindow.onPay)
        self.pushButton_7.clicked.connect(LoginWindow.onBack)
        self.pushButton_8.clicked.connect(LoginWindow.onEdit)
        self.pushButton_9.clicked.connect(LoginWindow.onFeedback)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(LoginWindow)
    # setupUi

    def retranslateUi(self, LoginWindow):
        LoginWindow.setWindowTitle(QCoreApplication.translate("LoginWindow", u"BSPHP\u6f14\u793a-\u767b\u5f55\u754c\u9762", None))
        self.groupBox.setTitle(QCoreApplication.translate("LoginWindow", u"\u516c\u544a\uff1a", None))
        self.label_notice.setText("")
        self.label_2.setText(QCoreApplication.translate("LoginWindow", u"\u767b\u5f55\u5bc6\u7801\uff1a", None))
        self.label.setText(QCoreApplication.translate("LoginWindow", u"\u767b\u5f55\u8d26\u53f7\uff1a", None))
        self.label_39.setText(QCoreApplication.translate("LoginWindow", u"\u9a8c \u8bc1 \u7801\uff1a", None))
        self.label_login_code.setText(QCoreApplication.translate("LoginWindow", u"\u70b9\u51fb\u83b7\u53d6", None))
        self.button_test_connect.setText(QCoreApplication.translate("LoginWindow", u"\u6d4b\u8bd5\u7f51\u7edc", None))
        self.button_check_version.setText(QCoreApplication.translate("LoginWindow", u"\u68c0\u6d4b\u7248\u672c", None))
        self.button_login.setText(QCoreApplication.translate("LoginWindow", u"\u8d26\u53f7\u767b\u5f55", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_login), QCoreApplication.translate("LoginWindow", u"\u767b\u5f55", None))
        self.label_6.setText(QCoreApplication.translate("LoginWindow", u"\u767b\u5f55\u5bc6\u7801\uff1a", None))
        self.pushButton.setText(QCoreApplication.translate("LoginWindow", u"\u6ce8\u518c\u8d26\u53f7", None))
        self.label_11.setText(QCoreApplication.translate("LoginWindow", u"\u8054\u7cfb\u90ae\u7bb1\uff1a", None))
        self.label_9.setText(QCoreApplication.translate("LoginWindow", u"\u5bc6\u4fdd\u7b54\u6848\uff1a", None))
        self.label_7.setText(QCoreApplication.translate("LoginWindow", u"\u518d\u6b21\u8f93\u5165\uff1a", None))
        self.label_8.setText(QCoreApplication.translate("LoginWindow", u"\u5bc6\u4fdd\u95ee\u9898\uff1a", None))
        self.comboBox_reg_wenti.setItemText(0, QCoreApplication.translate("LoginWindow", u"\u6211\u6bd5\u4e1a\u7684\u90a3\u4e00\u5e74?", None))
        self.comboBox_reg_wenti.setItemText(1, QCoreApplication.translate("LoginWindow", u"\u6211\u6700\u91cd\u8981\u7684\u4eba?", None))
        self.comboBox_reg_wenti.setItemText(2, QCoreApplication.translate("LoginWindow", u"\u6211\u7684\u5e78\u8fd0\u6570\u5b57?", None))
        self.comboBox_reg_wenti.setItemText(3, QCoreApplication.translate("LoginWindow", u"\u6211\u7684\u5c0f\u5b66\u540d\u5b57?", None))
        self.comboBox_reg_wenti.setItemText(4, QCoreApplication.translate("LoginWindow", u"\u6211\u7684\u51fa\u751f\u5730?", None))
        self.comboBox_reg_wenti.setItemText(5, QCoreApplication.translate("LoginWindow", u"\u6211\u7684\u5c0f\u5b66\u73ed\u4e3b\u4efb?", None))
        self.comboBox_reg_wenti.setItemText(6, QCoreApplication.translate("LoginWindow", u"\u621118\u5c81\u7684\u90a3\u4e00\u5e74\u662f?", None))

        self.label_5.setText(QCoreApplication.translate("LoginWindow", u"\u767b\u5f55\u8d26\u53f7\uff1a", None))
        self.label_13.setText(QCoreApplication.translate("LoginWindow", u"\u9a8c\u8bc1\u7801\uff1a", None))
        self.label_reg_code.setText(QCoreApplication.translate("LoginWindow", u"\u70b9\u51fb\u83b7\u53d6", None))
        self.label_12.setText(QCoreApplication.translate("LoginWindow", u"\u8054\u7cfb\u7535\u8bdd\uff1a", None))
        self.label_10.setText(QCoreApplication.translate("LoginWindow", u"\u8054 \u7cfb QQ\uff1a", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_reg), QCoreApplication.translate("LoginWindow", u"\u6ce8\u518c", None))
        self.pushButton_5.setText(QCoreApplication.translate("LoginWindow", u"\u89e3\u9664\u7ed1\u5b9a", None))
        self.label_14.setText(QCoreApplication.translate("LoginWindow", u"\u4f1a\u5458\u8d26\u53f7\uff1a", None))
        self.label_15.setText(QCoreApplication.translate("LoginWindow", u"\u4f1a\u5458\u5bc6\u7801\uff1a", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_unbind), QCoreApplication.translate("LoginWindow", u"\u89e3\u7ed1", None))
        self.label_16.setText(QCoreApplication.translate("LoginWindow", u"\u5145\u503c\u8d26\u53f7\uff1a", None))
        self.label_17.setText(QCoreApplication.translate("LoginWindow", u"\u767b\u5f55\u5bc6\u7801\uff1a", None))
        self.checkBox_pay_pass.setText(QCoreApplication.translate("LoginWindow", u"\u9a8c\u8bc1\u5bc6\u7801", None))
        self.label_18.setText(QCoreApplication.translate("LoginWindow", u"\u5145\u503c\u5361\u53f7\uff1a", None))
        self.label_19.setText(QCoreApplication.translate("LoginWindow", u"\u5145\u503c\u5bc6\u7801\uff1a", None))
        self.pushButton_6.setText(QCoreApplication.translate("LoginWindow", u"\u7acb\u5373\u5145\u503c", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_pay), QCoreApplication.translate("LoginWindow", u"\u5145\u503c", None))
        self.label_20.setText(QCoreApplication.translate("LoginWindow", u"\u767b\u5f55\u8d26\u53f7\uff1a", None))
        self.label_21.setText(QCoreApplication.translate("LoginWindow", u"\u65b0 \u5bc6 \u7801\uff1a", None))
        self.label_22.setText(QCoreApplication.translate("LoginWindow", u"\u518d\u6b21\u8f93\u5165\uff1a", None))
        self.label_23.setText(QCoreApplication.translate("LoginWindow", u"\u5bc6\u4fdd\u95ee\u9898\uff1a", None))
        self.comboBox_back_wenti.setItemText(0, QCoreApplication.translate("LoginWindow", u"\u6211\u6bd5\u4e1a\u7684\u90a3\u4e00\u5e74?", None))
        self.comboBox_back_wenti.setItemText(1, QCoreApplication.translate("LoginWindow", u"\u6211\u6700\u91cd\u8981\u7684\u4eba?", None))
        self.comboBox_back_wenti.setItemText(2, QCoreApplication.translate("LoginWindow", u"\u6211\u7684\u5e78\u8fd0\u6570\u5b57?", None))
        self.comboBox_back_wenti.setItemText(3, QCoreApplication.translate("LoginWindow", u"\u6211\u7684\u5c0f\u5b66\u540d\u5b57?", None))
        self.comboBox_back_wenti.setItemText(4, QCoreApplication.translate("LoginWindow", u"\u6211\u7684\u51fa\u751f\u5730?", None))
        self.comboBox_back_wenti.setItemText(5, QCoreApplication.translate("LoginWindow", u"\u6211\u7684\u5c0f\u5b66\u73ed\u4e3b\u4efb?", None))
        self.comboBox_back_wenti.setItemText(6, QCoreApplication.translate("LoginWindow", u"\u621118\u5c81\u7684\u90a3\u4e00\u5e74\u662f?", None))

        self.label_24.setText(QCoreApplication.translate("LoginWindow", u"\u5bc6\u4fdd\u7b54\u6848\uff1a", None))
        self.label_25.setText(QCoreApplication.translate("LoginWindow", u"\u9a8c\u8bc1\u7801\uff1a", None))
        self.label_back_code.setText(QCoreApplication.translate("LoginWindow", u"\u70b9\u51fb\u83b7\u53d6", None))
        self.pushButton_7.setText(QCoreApplication.translate("LoginWindow", u"\u627e\u56de\u5bc6\u7801", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_back), QCoreApplication.translate("LoginWindow", u"\u627e\u56de\u5bc6\u7801", None))
        self.label_27.setText(QCoreApplication.translate("LoginWindow", u"\u767b\u5f55\u8d26\u53f7\uff1a", None))
        self.label_28.setText(QCoreApplication.translate("LoginWindow", u"\u539f\u59cb\u5bc6\u7801\uff1a", None))
        self.label_29.setText(QCoreApplication.translate("LoginWindow", u"\u65b0 \u5bc6 \u7801\uff1a", None))
        self.label_30.setText(QCoreApplication.translate("LoginWindow", u"\u786e\u8ba4\u5bc6\u7801\uff1a", None))
        self.label_31.setText(QCoreApplication.translate("LoginWindow", u"\u9a8c \u8bc1 \u7801\uff1a", None))
        self.label_edit_code.setText(QCoreApplication.translate("LoginWindow", u"\u70b9\u51fb\u8f93\u5165", None))
        self.pushButton_8.setText(QCoreApplication.translate("LoginWindow", u"\u786e\u8ba4\u4fee\u6539", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_edit), QCoreApplication.translate("LoginWindow", u"\u4fee\u6539\u5bc6\u7801", None))
        self.label_32.setText(QCoreApplication.translate("LoginWindow", u"\u8d26\u53f7\uff1a", None))
        self.label_33.setText(QCoreApplication.translate("LoginWindow", u"\u5bc6\u7801\uff1a", None))
        self.label_34.setText(QCoreApplication.translate("LoginWindow", u"\u6807\u9898\uff1a", None))
        self.label_35.setText(QCoreApplication.translate("LoginWindow", u"\u8054\u7cfb\uff1a", None))
        self.label_36.setText(QCoreApplication.translate("LoginWindow", u"\u7c7b\u578b\uff1a", None))
        self.comboBox_feedback_type.setItemText(0, QCoreApplication.translate("LoginWindow", u"\u5efa\u8bae\u53cd\u9988", None))
        self.comboBox_feedback_type.setItemText(1, QCoreApplication.translate("LoginWindow", u"BUG", None))
        self.comboBox_feedback_type.setItemText(2, QCoreApplication.translate("LoginWindow", u"\u4f7f\u7528\u95ee\u9898", None))

        self.label_37.setText(QCoreApplication.translate("LoginWindow", u"\u5185\u5bb9\uff1a", None))
        self.label_38.setText(QCoreApplication.translate("LoginWindow", u"\u9a8c\u8bc1\u7801\uff1a", None))
        self.label_feedback_code.setText(QCoreApplication.translate("LoginWindow", u"\u70b9\u51fb\u83b7\u53d6", None))
        self.pushButton_9.setText(QCoreApplication.translate("LoginWindow", u"\u63d0 \u4ea4", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_feedback), QCoreApplication.translate("LoginWindow", u"\u610f\u89c1\u53cd\u9988", None))
    # retranslateUi

