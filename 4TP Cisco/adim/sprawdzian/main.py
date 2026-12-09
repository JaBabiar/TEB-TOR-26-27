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
        return f"{self.kod_pojazdu} Bateria: {self.bateria}% | Stawka: {self.stawka} zł | Status: {'Zajęta' if self.czy_wypozyczona else 'Wolna'}"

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


flota = [
    kukirin,
    Hulajnoga("Xiaomi-02", 85, 0.80, False),
    Hulajnoga("Ninebot-03", 12, 0.90, False),
    Hulajnoga("Motus-04", 54, 1.10, True),
    Hulajnoga("Bolt-05", 92, 0.75, False)
]

# 2. Filtrowanie gotowych do jazdy (wolne i bateria >= 15%)
gotowe_do_jazdy = list(filter(lambda h: not h.czy_wypozyczona and h.bateria >= 15, flota))

print("Gotowe do jazdy:")
for h in gotowe_do_jazdy:
    print(h)
print("-" * 40)

# 3. Sortowanie gotowych do jazdy malejąco po poziomie baterii
najbardziej_naladowane = sorted(gotowe_do_jazdy, key=lambda h: h.bateria, reverse=True)

print("Posortowane po baterii (od najwyższej):")
for h in najbardziej_naladowane:
    print(h)
print("-" * 40)

# 4. Mapowanie na komunikaty dla serwisu (hulajnogi wymagające ładowania < 20%)
do_ladowania = list(filter(lambda h: h.bateria < 20, flota))
raport_serwisowy = list(map(lambda h: f"DO ŁADOWANIA: {h.kod_pojazdu} ({h.bateria}%)", do_ladowania))

print("Raport serwisowy:")
print(raport_serwisowy)
print("-" * 40)

# 5. Agregacja danych (średnia bateria całej floty + łączny przychód z aktualnie wypożyczonych za 10 min)
srednia_bateria = sum(h.bateria for h in flota) / len(flota) if flota else 0

wypozyczone = list(filter(lambda h: h.czy_wypozyczona == True, flota))
przychod_10_min = sum(h.stawka * 10 for h in wypozyczone)

print(f"Średni poziom baterii we flocie: {srednia_bateria:.2f}%")
print(f"Potencjalny przychód z wypożyczonych (10 min): {przychod_10_min:.2f} zł")


