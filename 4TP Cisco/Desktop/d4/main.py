import sys

from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import QApplication, QMainWindow, QAbstractSlider
from PyQt6 import uic

class Okno(QMainWindow):
    def __init__(self):
        self.points = 0
        self.klik_power = 1
        self.klik_mn = 1
        super().__init__()
        uic.loadUi("main.ui", self)
        self.setWindowTitle("Okno")
        self.applyActions()
        self.aktualne_punkty.setText(f"Punkty: {self.points}")

    def applyActions(self):
        self.klikacz.clicked.connect(self.handlePointClick)
        self.klik_1.clicked.connect(self.handleShop)
        self.klik_5.clicked.connect(self.handleShop)
        self.mn_1.clicked.connect(self.handleShop)
        self.mn_5.clicked.connect(self.handleShop)
        self.mn_68.clicked.connect(self.handleShop)

    def handlePointClick(self):
        self.points += self.klik_power * self.klik_mn
        self.aktualne_punkty.setText(f"Punkty: {self.points}")

    def handleShop(self):
        sender = self.sender()
        sender_opt = sender.text().split(" ")
        if sender_opt[1] == "klik":
            print(int(sender_opt[0]))
            self.klik_power += int(sender_opt[0])
        if sender_opt[1] == "mn":
            self.klik_mn += int(sender_opt[0])
        print(f"klik: {self.klik_power}, MN:  {self.klik_mn}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    okno = Okno()
    okno.show()
    sys.exit(app.exec())

