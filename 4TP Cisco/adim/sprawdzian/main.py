class Hulajnoga:
    def __init__(self, kod_pojazdu, bateria, stawka_za_min, czy_wypozyczona=False):
        self.kod_pojazdu = kod_pojazdu
        self.czy_wypozyczona = czy_wypozyczona

        if(bateria > 100 or bateria < 0):
            raise ValueError("niepoprawna wartość bateri")
        
        self.bateria = bateria
        """
        if stawka_za_min < 0:
            self.stawka = 0.5
        else:
            self.stawka = stawka_za_min
        """
        self.stawka = 0.5 if stawka_za_min <= 0 else stawka_za_min 

    def __str__(self):
        return f"{self.kod_pojazdu} Bateria: {self.bateria}% | Stawka: {self.stawka} zł | Status: {"Zajęta" if self.czy_wypozyczona else "Wolna"}"

    def wypozycz(self):
        if self.czy_wypozyczona == True or self.bateria < 15:
            return "Hulajnoga nie może być wypożyczona"
        
        self.czy_wypozyczona = True
        return True
    
    def zakoncz_przejaz(self, minuty, zuzycie_baterii):
        if self.czy_wypozyczona == False or minuty < 1:
            return "Hulajnoga nie jest wypożyczona"
        
        self.czy_wypozyczona = False
        self.bateria = self.bateria - zuzycie_baterii if self.bateria - zuzycie_baterii >= 0 else 0
        return f"Koszt przejazdu {self.stawka * minuty} zł"

    
kukirin = Hulajnoga("Kukirin-01", 15, 0)
print(kukirin)
print(kukirin.wypozycz())

print(kukirin.zakoncz_przejaz(67, 70))
