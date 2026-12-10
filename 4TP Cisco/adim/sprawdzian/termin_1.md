# Sprawdzian praktyczny: Programowanie obiektowe i kolekcje (Python)
**Czas pracy:** 25 minut | **Maksymalna liczba punktów:** 15 pkt

**Cel zadania:** Stwórz mini-aplikację konsolową do zarządzania zawodnikami sekcji e-sportowej — od definicji profilu gracza po analizę statystyk całej drużyny.

---

## Część 1. Klasa `Gracz` (7 pkt)

Utwórz klasę `Gracz` reprezentującą pojedynczego zawodnika w drużynie:

1. **Konstruktor `__init__(self, nick, rating, godziny_treningu, czy_aktywny=True)` (3 pkt):**
   * Przypisz `nick` oraz `czy_aktywny` do atrybutów obiektu.
   * **Prosta walidacja:**
     * Jeśli `rating < 0` lub `rating > 3000`, ustaw `self.rating = 1000`. W przeciwnym razie przypisz przekazaną wartość.
     * Jeśli `godziny_treningu < 0`, ustaw `self.godziny_treningu = 0`. W przeciwnym razie przypisz `godziny_treningu`.
2. **Metoda `__str__(self)` (2 pkt):**
   * Zwróć napis w formacie:
     `"[nick] | Rating: [rating] pkt | Trening: [godziny_treningu]h | Status: [Aktywny / Rezerwa]"`
     *(Jeśli `czy_aktywny` jest `True`, wyświetl `"Aktywny"`, w przeciwnym razie `"Rezerwa"`).*
3. **Metoda `trenuj(self, godziny)` (2 pkt):**
   * Jeśli gracz jest aktywny (`czy_aktywny == True`) **ORAZ** `godziny > 0`:
     * dodaj `godziny` do `self.godziny_treningu`, zwiększ `self.rating` o `15` punktów i zwróć `"Trening zaliczony"`.
   * W przeciwnym razie zwróć `"Gracz na rezerwie lub błędny czas"`.

---

## Część 2. Operacje na liście zawodników (8 pkt)

Utwórz listę `druzyna` zawierającą **4 obiektów** klasy `Gracz` (różne ratingi i liczby godzin, minimum jeden gracz na rezerwie `czy_aktywny=False`), a następnie wykonaj polecenia:

1. **`filter()` + `lambda` (2 pkt):** Utwórz listę `aktywny_sklad`, zawierającą tylko graczy z `czy_aktywny == True`.
2. **`sorted()` + `lambda` (2 pkt):** Utwórz listę `ranking`, układającą wszystkich graczy z listy `druzyna` malejąco według `rating` (`reverse=True`).
3. **`map()` + `lambda` (2 pkt):** Utwórz listę napisów `nicki`, zawierającą wyłącznie same nicki wszystkich graczy z listy `druzyna` (np. `['s1mple', 'NiKo', ...]`).
4. **Agregacja danych (2 pkt):** Oblicz i wypisz na ekranie **średni rating** wszystkich graczy w drużynie oraz **łączną sumę godzin treningu** całej drużyny.

---
