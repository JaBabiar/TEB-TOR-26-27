# Zadanie z łączenia z bazą danych – Grupa B (edycja świąteczna)

## Tworzenie bazy danych

```sql
CREATE DATABASE IF NOT EXISTS JarmarkSwiateczny;

USE JarmarkSwiateczny;

CREATE TABLE IF NOT EXISTS prezenty (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nazwa VARCHAR(128) NOT NULL,
    producent VARCHAR(64) NOT NULL,
    cena DECIMAL(10, 2) NOT NULL
);

INSERT INTO prezenty (nazwa, producent, cena)
VALUES
    ('Bombka szklana', 'Fabryka Błysku', 19.99),
    ('Zestaw pierników', 'Piernikowy Zakątek', 29.50),
    ('Lampki choinkowe LED', 'Zimowe Światło', 59.99),
    ('Kubek z reniferem', 'Ciepły Dom', 34.99),
    ('Koc w kratę', 'Przytulna Zima', 89.99),
    ('Świeca o zapachu cynamonu', 'Magia Świąt', 39.99),
    ('Skarpety świąteczne', 'Warsztat Elfów', 24.99),
    ('Kalendarz adwentowy', 'Słodka Gwiazdka', 49.99),
    ('Pluszowy miś', 'Kraina Zabawek', 69.99),
    ('Figurka dziadka do orzechów', 'Świąteczny Warsztat', 79.99);

```

## Zadanie

* Połącz się z bazą danych `JarmarkSwiateczny`
* Wypisz wszystkie produkty z tabeli `prezenty`
* Do wypisania produktu skorzystaj ze znaczników:
* `h3` – dla nazwy
* `p` – dla producenta
* `span` – dla ceny
