import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel
from PyQt6 import uic

class Okno(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("main.ui", self)
        self.akcje()
        self.widget_2.setLayout(QVBoxLayout())

    def akcje(self):
        self.pushButton.clicked.connect(self.handleNoteAdd)

    def handleNoteAdd(self):
        if self.lineEdit.text() == "" or self.lineEdit.text().strip()  == "":
            return
        nowa_notatka = QLabel(self.lineEdit.text())
        self.widget_2.layout().addWidget(nowa_notatka)
        self.lineEdit.setText("");






if __name__ == "__main__":
    app = QApplication(sys.argv)
    okno = Okno()
    okno.show()
    sys.exit(app.exec())
