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
  
## Cz 3 - kolekcje + lambda

Poniżej definicji klasy napisz część główną programu, w której zasymulujesz działanie systemu:

- Inicjalizacja floty:

   - Utwórz listę flota zawierającą minimum 6 obiektów klasy Hulajnoga o różnych kodach, różnych poziomach baterii (w tym min. jedną poniżej 15% i jedną z błędną wartością przy tworzeniu, np. 120%), różnych stawkach i statusach.
   - Wywołaj na wybranych obiektach z listy metody wypozycz(), zakoncz_przejazd() oraz doladuj(), aby przetestować zmianę ich stanu.
- Wyszukiwanie pojazdów dla klienta (filter + sorted z lambda):
   - Używając funkcji filter() i wyrażenia lambda, utwórz listę gotowe_do_jazdy zawierającą wyłącznie hulajnogi, które nie są wypożyczone oraz mają minimum 15% baterii.
   - Używając funkcji sorted() i wyrażenia lambda, posortuj listę gotowe_do_jazdy do nowej listy najlepsze_oferty malejąco według poziomu baterii (od najbardziej naładowanej).

- Generowanie powiadomień serwisowych (map z lambda):
   - Używając filter() oraz map() z wyrażeniami lambda, wygeneruj listę komunikatów tekstowych alerty_serwisowe dla wszystkich hulajnóg, których bateria spadła poniżej 20%.

   - Każdy element listy powinien mieć postać: `"SERWIS: Pojazd [kod_pojazdu] wymaga ładowania (pozostało [bateria_procent]%)".`

- Raport dla centrali (agregacja danych – suma i średnia):

   - Oblicz i wypisz średni poziom naładowania baterii wszystkich hulajnóg we flocie

   - Oblicz i wypisz potencjalny łączny przychód na minutę, jaki generowałaby cała flota, gdyby wszystkie hulajnogi były jednocześnie wypożyczone (suma stawka_za_min wszystkich pojazdów).

   - Oblicz i wypisz łączną kwotę, jaką trzeba by dopłacić za brakujące procenty baterii we całej flocie, zakładając, że doładowanie 1% baterii kosztuje 0.15 zł (suma (100 - bateria_procent) * 0.15 dla każdego pojazdu).
