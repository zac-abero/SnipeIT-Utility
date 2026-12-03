import sys
import snipe_it_utilityfunctions
from PyQt6.QtWidgets import QCheckBox, QFormLayout, QLabel, QMainWindow, QApplication, QStackedLayout, QVBoxLayout, QWidget, QPushButton, QLineEdit, QMessageBox
from PyQt6.QtGui import QFont, QIcon, QAction
from PyQt6.QtCore import pyqtSlot, Qt


class App(QMainWindow):

    def __init__(self):
        super().__init__()
        self.title = 'SnipeIT Utility'
        self.left = center_x = (QApplication.primaryScreen().size().width() - 400) // 2
        self.top = center_y = (QApplication.primaryScreen().size().height() - 250) // 2
        self.width = 400
        self.height = 250
        self.initUI()
 
    def initUI(self):
        self.setWindowTitle(self.title)
        self.setGeometry(self.left, self.top, self.width, self.height)
        self.addAction(QAction('Quit', self, shortcut='Ctrl+Q', triggered=self.close))
        self.setWindowIcon(QIcon('assets/snipeit.jpg'))
        
        central = QWidget()

        self.setCentralWidget(central)
        self.layout = QVBoxLayout(central)
        self.setLayout(self.layout)

        self.layout.addWidget(QLabel('Identikey:'))
        self.identikey = QLineEdit(self)
        self.layout.addWidget(self.identikey)

        self.layout.addWidget(QLabel('URL:'))
        self.url = QLineEdit(self)
        self.layout.addWidget(self.url)


        self.layout.addWidget(QLabel('API key:'))
        self.apikey = QLineEdit(self, echoMode=QLineEdit.EchoMode.Password)
        self.layout.addWidget(self.apikey)


        self.layout.addWidget(QLabel('QA?'))
        self.qa = QCheckBox(self, text='', checked=True)
        self.layout.addWidget(self.qa)

        self.layout.addWidget(QPushButton('Login', self, clicked=self.login))

        # show the window
        self.setCentralWidget(central)

        self.show()
        self.show()
        
    @pyqtSlot()
    def login(self):
        print(self.identikey.text())
        print(self.url.text())
        print(self.apikey.text())
        print(self.qa.checkState())

        # check validity of API key, open new window if valid, show error message if not
        if self.url.text() == '' or self.apikey.text() == '':
            QMessageBox.critical(self, 'Error', 'Please enter both a URL and API key.')
        if self.url.text() != '' and self.apikey.text() != '':
            if snipe_it_utilityfunctions.SnipeIT_API_Utility(self.url.text(), self.apikey.text(), self.qa.checkState()).validate_api_token(self.url.text(), self.apikey.text()):
                print("API key is valid.")
                self.api_window = APIWindow(self.url.text(), self.apikey.text(), self.qa.checkState())
                self.api_window.show()
            else:
                QMessageBox.critical(self, 'Error', 'Invalid API key or URL.')
            return

class APIWindow(QMainWindow):
    def __init__(self, url, api_key, qa):
        super().__init__()
        self.title = 'SnipeIT Utility - API'
        self.left = center_x = (QApplication.primaryScreen().size().width() - 400) // 2
        self.top = center_y = (QApplication.primaryScreen().size().height() - 250) // 2
        self.width = 400
        self.height = 250
        self.url = url
        self.api_key = api_key
        self.qa = qa
        self.initUI()

    def initUI(self):
        self.setWindowTitle(self.title)
        self.setGeometry(self.left, self.top, self.width, self.height)
        self.addAction(QAction('Quit', self, shortcut='Ctrl+Q', triggered=self.close))
        self.setWindowIcon(QIcon('assets/snipeit.jpg'))

        self.text = QLabel('API Window', self)
        self.text.setFont(QFont('Arial', 500))
        
        central = QWidget()

        self.setCentralWidget(central)
        self.layout = QVBoxLayout(central)
        self.setLayout(self.layout)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    sys.exit(app.exec())