# Zadanie z łączenia z bazą danych – Grupa C (edycja zimowa)

## Tworzenie bazy danych

```sql
CREATE DATABASE IF NOT EXISTS SklepZimowy
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_polish_ci;

USE SklepZimowy;

CREATE TABLE IF NOT EXISTS sprzet (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nazwa VARCHAR(128) NOT NULL,
    producent VARCHAR(64) NOT NULL,
    cena DECIMAL(10, 2) NOT NULL
);

INSERT INTO sprzet (nazwa, producent, cena)
VALUES
    ('Narty zjazdowe', 'Atomic', 1299.99),
    ('Deska snowboardowa', 'Burton', 1499.99),
    ('Kask narciarski', 'Uvex', 349.99),
    ('Gogle z filtrem UV', 'Oakley', 429.50),
    ('Rękawice termiczne', 'Reusch', 189.99),
    ('Kijki narciarskie', 'Leki', 159.99),
    ('Buty narciarskie', 'Salomon', 899.99),
    ('Kurtka zimowa', 'Columbia', 649.99),
    ('Termos stalowy 0,75 l', 'Stanley', 179.99),
    ('Sanki drewniane', 'Zimowy Las', 219.99);

```

## Zadanie

* Połącz się z bazą danych `SklepZimowy`
* Wypisz wszystkie pozycje z tabeli `sprzet`
* Do wypisania każdego produktu skorzystaj ze znaczników:
* `h3` – dla nazwy
* `p` – dla producenta
* `span` – dla ceny


* Zadbaj o poprawny HTML pod kątem dostępności
