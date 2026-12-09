# Wymagania Aplikacji 

## Cz 1 - Klasa 

Zdefiniuj klasę hulajnoga reprezenentujaca pojazd we flocie 
1. Konstruktor przyjmuje wartości (kod_pojazdu, bateria, stawka_za_min, czy_wypozyczona=False)
   - Przypisuje kod_pojazdu oraz czy_wypozyczona 
   - sprawdza czy bateria mieści się w przedziale 0 do 100
   - jeżeli stawka jest mniejsza od 0 ustaw minimalna stawke (0.5)
2. Reprezentacja Tekstowa
   - Zwraca czytelny status 
   - `[kod_pojazdu] Bateria: [bateria] | Stawka: [stawka] | Status: [czy_wypozyczona]`

## Cz2 - Logika

Do klasy Hulajnoga dodaj trzy metody cyklu życia

1. wypozycz(self)
   - Można wykonać tylko gdy jest wolna (czy_wypozyczona = False ) oraz poziom batrii jest minimum 15%
   - Jeżeli spełniamy warunki zwraca True i ustawia wypozyczenie na True
2. zakoncz_przejaz(self, minuty, zuzycie_baterii)
   - Metoda działa tylko gdy jest wypożyczona oraz minuty > 0 
   - zmienia wypozyczenie na False 
   - odejmuje zuzycie baterii od aktualnego stanu, nie może spaść poniżej 0 
   - Zwraca koszt pojazdu jako minuty * stawka, jeżeli metoda nie może zostać wykonana, zwraca  komunikat, nie była wypożyczona 
3. doladuj(self,procent)
   - Zwiększa poziom baterii o podanana wartosc ( jesli procent przekracza 100% zostaw na 100%)