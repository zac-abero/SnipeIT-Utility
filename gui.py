from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QApplication, QMainWindow

import sys

class MyWindow(QMainWindow):

	
    def __init__(self):
        super(MyWindow,self).__init__()
        self.initUI()

    def button_clicked(self):
        print("retiring")

    def initUI(self):
        self.setGeometry(200, 200, 300, 300)
        self.setWindowTitle("SnipeIT Utility")

        self.label = QtWidgets.QLabel(self)
        self.label.setText("Login")
        self.label.move(30, 150)

        self.b1 = QtWidgets.QPushButton(self)
        self.b1.setText("Retire Assets")
        self.b1.clicked.connect(self.button_clicked)


def window():
    app = QApplication(sys.argv)
    win = MyWindow()
    win.show()
    sys.exit(app.exec())

window()