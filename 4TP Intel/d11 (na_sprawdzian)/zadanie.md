# Cel Zadania 

Tworzenie aplikacji kalkulatora rabatowego. 
Program ma pobierać cenę produktu  oraz wybierać wysokość rabatu, 
a następnie obliczać i wyświetlać kwotę oszczeności oraz cenę końcowa po zniżce

## Cz1 = Projektowanie interfejsu

MainWindow
1. Etykieta `QLabel` - Tekst: Kalkulator Rabatowy
2. Pole tekstowe na cenę `QLineEdit`
   - PlaceholderText: Podaj cenę w zł 
   - objectName: pole_cena
3. Lista rozwijana Rabatu `QComboBox`
   - Opcje 0%, 10%, 25%, 50%
4. Przycisk obliczajacy `QPushButton`
   - Oblicz
   - Zmień nazwe obiektu
5. Przycisk czyszczacy `QPushButton`
   - wyczyść
   - Zmień nazwe obiektu
6. Etykiety Wynikowe
   - Pierwsza (Rabat: z tektstem poczatkowym oszczeedzasz : 0.00 zl)
   - druga (Cena po rabacie)
Układ dowolny reposonsywny dla całego pliku 


## Cz2 - Style

## Cz3 - Logika 

1. Inicjalizacja i podpięcie sygnałów - Wczytanie pliku .ui
2. pobieranie danych i obliczenia ( metoda na btn_oblicz)
   - Pobiera tekst z pola cena 
   - pobiera wartość rabatu 
   - oblicza kwote rabatu i końcowa ("Cena po rabacie")
3. Walidacja danych 
   - Zabezpiecz program by nie zwracał błędów gdy pola sa puste
4. Btn Wyczysc czyści pola formularzy 
