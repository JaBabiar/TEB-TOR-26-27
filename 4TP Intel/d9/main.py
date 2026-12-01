import sys
from PyQt6.QtWidgets import QApplication, QMainWindow,QPushButton
from PyQt6 import uic

class Okno(QMainWindow):
    def __init__(self):
        super().__init__()
        self.punkty = 0
        self.setWindowTitle("Okno")
        uic.loadUi("main.ui", self)
        self.setActions()
        self.aktualne_punkty.setText(f"Punkty: {self.punkty}")

    def setActions(self):
        self.klikacz.clicked.connect(self.handleKlikaczClick)
        self.klik_1.clicked.connect(self.handleBuyMenu)
        self.klik_5.clicked.connect(self.handleBuyMenu)
        self.mn_1.clicked.connect(self.handleBuyMenu)
        self.mn_5.clicked.connect(self.handleBuyMenu)
        self.mn_67.clicked.connect(self.handleBuyMenu)

    def handleKlikaczClick(self):
        self.punkty += 1
        self.aktualne_punkty.setText(f"Punkty: {self.punkty}")

    def handleBuyMenu(self):



if __name__ == "__main__":
    app = QApplication(sys.argv)
    okno = Okno()
    okno.show()
    sys.exit(app.exec())
