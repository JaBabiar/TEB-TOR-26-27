class Konto:
    def __init__(self, wlasciciel, saldo):
        if type(saldo) != int and type(saldo) != float:
            raise TypeError("Zly typ danych")
        if saldo < 0:
            raise ValueError("za biednie")
        self.wlasciciel = wlasciciel
        self.saldo = saldo

    def wplac(self, kwota):
        if kwota <= 0:
            raise  ValueError("wez cos dodaj")
        self.saldo += kwota
        return  self.saldo

    def wyplac(self, kwota):
        if kwota <= 0:
            raise  ValueError("wez cos dodaj")
        if kwota > self.saldo:
            raise ValueError("Nie masz kasy boo hoo ")
        self.saldo -= kwota
        return self.saldo