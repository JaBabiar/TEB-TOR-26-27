import sys
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QComboBox


class Okno(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("untitled.ui", self)
        self.actionLoad()

    def actionLoad(self):
        self.btn_oblicz.clicked.connect(self.handleOblicz)
        #self.btn_clear.clicked.connect(self.handleClear)

    def handleOblicz(self):
        print("oblicz")
        cena = self.pole_cena.text()

        rabat_txt = self.rabat.currentText().replace("%", "")
        rabat_int = 1 - int(rabat_txt)/100
        print(int(cena) * rabat_int)
        print(int(cena)- int(cena) * rabat_int)

        self.label.setText(f"Oszczędzasz: {int(cena) * rabat_int} zł")
        self.label_2.setText(f"Rabat: {int(cena)- int(cena) * rabat_int} zł")






if __name__ == "__main__":
    app = QApplication(sys.argv)
    okno = Okno()
    okno.show()
    sys.exit(app.exec())

