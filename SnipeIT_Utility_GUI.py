import sys
import snipe_it_utilityfunctions
from PyQt6.QtWidgets import QCheckBox, QFileDialog, QFormLayout, QLabel, QMainWindow, QApplication, QProgressBar, QStackedLayout, QTextEdit, QVBoxLayout, QWidget, QPushButton, QLineEdit, QMessageBox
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

        self.login_button = QPushButton('Login', self, clicked=self.login)
        self.layout.addWidget(self.login_button)

        # show the window
        self.setCentralWidget(central)

        self.show()
        self.show()
        
    @pyqtSlot()
    def login(self):
        print(self.identikey.text())
        print(self.url.text())
        print(self.apikey.text())

        # check validity of API key, open new window if valid, show error message if not
        if self.url.text() == '' or self.apikey.text() == '':
            QMessageBox.critical(self, 'Error', 'Please enter both a URL and API key.')
        if self.url.text() != '' and self.apikey.text() != '':
            # briefly call the utility function to validate API key
            if snipe_it_utilityfunctions.SnipeIT_API_Utility(self.url.text(), self.apikey.text()).validate_api_token(self.url.text(), self.apikey.text()):
                print("API key is valid.")
                self.api_window = APIWindow(self.url.text(), self.apikey.text())
                self.close()
                self.api_window.show()
            else:
                QMessageBox.critical(self, 'Error', 'Invalid API key or URL.')
            return

class APIWindow(QMainWindow):
    def __init__(self, url, api_key):
        super().__init__()
        self.title = 'SnipeIT Utility - API'
        self.left = center_x = (QApplication.primaryScreen().size().width() - 400) // 2
        self.top = center_y = (QApplication.primaryScreen().size().height() - 250) // 2
        self.width = 400
        self.height = 250
        self.url = url
        self.api_key = api_key
        self.initUI()

    def initUI(self):
        self.setWindowTitle(self.title)
        self.setGeometry(self.left, self.top, self.width, self.height)
        self.addAction(QAction('Quit', self, shortcut='Ctrl+Q', triggered=self.close))
        self.setWindowIcon(QIcon('assets/snipeit.jpg'))
        self.snipeit = snipe_it_utilityfunctions.SnipeIT_API_Utility(self.url, self.api_key)
        
        central = QWidget()        
        self.setCentralWidget(central)
        self.layout = QFormLayout(central)
        self.setLayout(self.layout)

        self.layout.addWidget(QLabel('Bulk Retire Assets'))
        self.retire = QPushButton('Retire Assets', self, clicked=self.open_retire_window)
        self.layout.addWidget(self.retire)

        self.layout.addWidget(QLabel('Bulk Check-in Assets'))
        self.checkin = QPushButton('Check-in Assets', self, clicked=self.open_retire_window)
        self.layout.addWidget(self.checkin)


    @pyqtSlot()
    def open_retire_window(self):
        # retire assets using the SnipeIT_API_Utility class on button click
        # self.snipeit.batch_retire_assets(status_id=3, notes="Retired via API by Zac Abero for #10995, ITLP/ECEE Surplus Property Disposal - Summer 2026 (Hardware refresh)", archived=1)
        self.retireWindow = RetireWindow(self.url, self.api_key)
        self.retireWindow.show()
        return

    def open_checkin_window(self):
        # check-in assets using the SnipeIT_API_Utility class on button click
        self.checkinWindow = CheckinWindow(self.url, self.api_key)
        self.checkinWindow.show()
        return

class RetireWindow(QMainWindow):
    def __init__(self, url, api_key):
        super().__init__()
        self.title = 'SnipeIT Utility - Retire Assets'
        self.left = center_x = (QApplication.primaryScreen().size().width() - 400) // 2
        self.top = center_y = (QApplication.primaryScreen().size().height() - 250) // 2
        self.width = 400
        self.height = 250
        self.url = url
        self.api_key = api_key
        self.input_csv = ""
        self.output_csv = ""
        self.initUI()

    def initUI(self):
        self.setWindowTitle(self.title)
        self.setGeometry(self.left, self.top, self.width, self.height)
        self.addAction(QAction('Quit', self, shortcut='Ctrl+Q', triggered=self.close))
        self.setWindowIcon(QIcon('assets/snipeit.jpg'))

        central = QWidget()        
        self.setCentralWidget(central)
        self.layout = QFormLayout(central)
        self.setLayout(self.layout)

        self.input_file_text = QLabel('Retire Assets, select a .csv file', self)
        self.input_file_text.setFont(QFont('Arial', 10))
        self.assets_file_button = QPushButton("Open File", self)
        self.assets_file_button.clicked.connect(self.open_input_file)

        self.layout.addWidget(self.input_file_text)
        self.layout.addWidget(self.assets_file_button)

        self.output_file_text = QLabel('Output File, select a .csv file', self)
        self.output_file_text.setFont(QFont('Arial', 10))
        self.output_file_button = QPushButton("Open File", self)
        self.output_file_button.clicked.connect(self.open_output_file)

        self.layout.addWidget(self.output_file_text)
        self.layout.addWidget(self.output_file_button)

        self.text = QLabel('Add a note for retirement', self)
        self.text.setFont(QFont('Arial', 10))
        self.notes_input = QTextEdit(self)
        self.notes_input.setMaximumHeight(100)

        self.layout.addWidget(self.text)
        self.layout.addWidget(self.notes_input)

        self.text = QLabel('Retire Assets', self)
        self.text.setFont(QFont('Arial', 10))
        self.retire_button = QPushButton("Retire Assets", self)
        self.retire_button.clicked.connect(self.run_retire)

        self.layout.addWidget(self.text)
        self.layout.addWidget(self.retire_button)

    def open_input_file(self):

        # Create dialog
        dialog = QFileDialog(self)
        dialog.setWindowTitle("Open File")
        dialog.setFileMode(QFileDialog.FileMode.ExistingFile)  # Only existing files
        dialog.setViewMode(QFileDialog.ViewMode.Detail)      # Detail view

        # Show dialog
        if dialog.exec():
            files = dialog.selectedFiles()
            if files[0].lower().endswith('.csv'):
                    print("Selected file:", files[0])
                    self.input_file_text.setText(f"Selected input file: {files[0]}")  # Update the label with the selected file path
                    self.input_csv = files[0]  # Store the selected file path in a variable 
            else: 
                QMessageBox.critical(self, 'Error', 'Please select a valid CSV file.')
        return

    def open_output_file(self):

        # Create dialog
        dialog = QFileDialog(self)
        dialog.setWindowTitle("Open File")
        dialog.setFileMode(QFileDialog.FileMode.ExistingFile)  # Only existing files
        dialog.setViewMode(QFileDialog.ViewMode.Detail)      # Detail view

        # Show dialog
        if dialog.exec():
            files = dialog.selectedFiles()
            if files[0].lower().endswith('.csv'):
                print("Selected file:", files[0])
                self.output_file_text.setText(f"Selected output file: {files[0]}")  # Update the label with the selected file path
                self.output_csv = files[0]  # Store the selected file path in a variable
            else:
                QMessageBox.critical(self, 'Error', 'Please select a valid CSV file.')
        return

    def run_retire(self):
        self.setWindowTitle('Retiring Assets...')


        # Sanity Check
        self.ConfirmationWindow = AreYouSureDialog(self)
        self.ConfirmationWindow.show()

        if self.ConfirmationWindow.exec() == QMessageBox.StandardButton.Yes:
            print("User confirmed retirement of assets.")

            # call the utility function to retire assets
            self.snipeit = snipe_it_utilityfunctions.SnipeIT_API_Utility(self.url, self.api_key)
            # status id 3 = retired in snipeit, archived = 1 means the asset will be archived
            print(self.notes_input.toPlainText())
            self.snipeit.batch_retire_assets(status_id="3", notes=self.notes_input.toPlainText(), archived=1, input_csv=self.input_csv, output_csv=self.output_csv)

            # self.progress = ProgressBar(parent=self, title="Retiring Assets", text="Retiring assets, please wait...")
            # self.progress.show()

        else:
            print("User canceled retirement of assets.")
            return    

class CheckinWindow(QMainWindow):
    def __init__(self, url, api_key):
        super().__init__()
        self.title = 'SnipeIT Utility - Check-in Assets'
        self.left = center_x = (QApplication.primaryScreen().size().width() - 400) // 2
        self.top = center_y = (QApplication.primaryScreen().size().height() - 250) // 2
        self.width = 400
        self.height = 250
        self.url = url
        self.api_key = api_key
        self.input_csv = ""
        self.output_csv = ""
        self.initUI()

    def initUI(self):
        self.setWindowTitle(self.title)
        self.setGeometry(self.left, self.top, self.width, self.height)
        self.addAction(QAction('Quit', self, shortcut='Ctrl+Q', triggered=self.close))
        self.setWindowIcon(QIcon('assets/snipeit.jpg'))



    def open_input_file(self):

        # Create dialog
        dialog = QFileDialog(self)
        dialog.setWindowTitle("Open File")
        dialog.setFileMode(QFileDialog.FileMode.ExistingFile)  # Only existing files
        dialog.setViewMode(QFileDialog.ViewMode.Detail)      # Detail view

        # Show dialog
        if dialog.exec():
            files = dialog.selectedFiles()
            if files[0].lower().endswith('.csv'):
                    print("Selected file:", files[0])
                    self.input_file_text.setText(f"Selected input file: {files[0]}")  # Update the label with the selected file path
                    self.input_csv = files[0]  # Store the selected file path in a variable 
            else: 
                QMessageBox.critical(self, 'Error', 'Please select a valid CSV file.')
        return

class ProgressBar(QMessageBox):
    def __init__(self, parent=None, title="Progress", text="Processing..."):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setText(text)
        self.setStandardButtons(QMessageBox.StandardButton.NoButton)

class AreYouSureDialog(QMessageBox):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Are you sure?")
        self.setText("Are you sure you want to retire these assets?")
        self.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        self.setDefaultButton(QMessageBox.StandardButton.No)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    sys.exit(app.exec())