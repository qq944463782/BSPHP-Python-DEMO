# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Main.ui'
##
## Created by: Qt User Interface Compiler version 5.15.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(627, 271)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setMinimumSize(QSize(0, 150))
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        font.setWeight(QFont.Weight.Bold)
        self.groupBox.setFont(font)
        self.verticalLayout_2 = QVBoxLayout(self.groupBox)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_desc = QLabel(self.groupBox)
        self.label_desc.setObjectName(u"label_desc")

        self.verticalLayout_2.addWidget(self.label_desc)

        self.verticalLayout.addWidget(self.groupBox)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setFont(font)

        self.gridLayout.addWidget(self.pushButton, 0, 0, 1, 1)

        self.pushButton_2 = QPushButton(self.centralwidget)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setFont(font)

        self.gridLayout.addWidget(self.pushButton_2, 0, 1, 1, 1)

        self.pushButton_3 = QPushButton(self.centralwidget)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setFont(font)

        self.gridLayout.addWidget(self.pushButton_3, 0, 2, 1, 1)

        self.pushButton_7 = QPushButton(self.centralwidget)
        self.pushButton_7.setObjectName(u"pushButton_7")
        self.pushButton_7.setFont(font)

        self.gridLayout.addWidget(self.pushButton_7, 0, 3, 1, 1)

        self.pushButton_4 = QPushButton(self.centralwidget)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setFont(font)

        self.gridLayout.addWidget(self.pushButton_4, 1, 0, 1, 1)

        self.pushButton_5 = QPushButton(self.centralwidget)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.pushButton_5.setFont(font)

        self.gridLayout.addWidget(self.pushButton_5, 1, 1, 1, 1)

        self.pushButton_6 = QPushButton(self.centralwidget)
        self.pushButton_6.setObjectName(u"pushButton_6")
        self.pushButton_6.setFont(font)

        self.gridLayout.addWidget(self.pushButton_6, 1, 2, 1, 1)

        self.pushButton_8 = QPushButton(self.centralwidget)
        self.pushButton_8.setObjectName(u"pushButton_8")
        self.pushButton_8.setFont(font)

        self.gridLayout.addWidget(self.pushButton_8, 1, 3, 1, 1)

        self.verticalLayout.addLayout(self.gridLayout)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusBar = QStatusBar(MainWindow)
        self.statusBar.setObjectName(u"statusBar")
        MainWindow.setStatusBar(self.statusBar)

        self.retranslateUi(MainWindow)
        self.pushButton.clicked.connect(MainWindow.onTestConnect)
        self.pushButton_2.clicked.connect(MainWindow.onEndTime)
        self.pushButton_3.clicked.connect(MainWindow.onBind)
        self.pushButton_7.clicked.connect(MainWindow.onOpenUrl)
        self.pushButton_4.clicked.connect(MainWindow.onUserInfo)
        self.pushButton_5.clicked.connect(MainWindow.onVerify)
        self.pushButton_6.clicked.connect(MainWindow.onLoginStatus)
        self.pushButton_8.clicked.connect(MainWindow.onSoftInfo)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"\u8f6f\u4ef6\u63cf\u8ff0\uff1a", None))
        self.label_desc.setText("")
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u" \u7f51 \u7edc \u6d4b \u8bd5 ", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"\u5230\u671f\u65f6\u95f4", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"\u53d6\u7ed1\u5b9a\u7279\u5f81", None))
        self.pushButton_7.setText(QCoreApplication.translate("MainWindow", u"\u6253\u5f00url", None))
        self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"\u53d6\u7528\u6237\u4fe1\u606f", None))
        self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"\u53d6\u9a8c\u8bc1\u6570\u636e", None))
        self.pushButton_6.setText(QCoreApplication.translate("MainWindow", u"\u53d6\u767b\u5f55\u72b6\u6001", None))
        self.pushButton_8.setText(QCoreApplication.translate("MainWindow", u"\u83b7\u53d6\u8f6f\u4ef6\u57fa\u672c\u914d\u7f6e", None))
    # retranslateUi
