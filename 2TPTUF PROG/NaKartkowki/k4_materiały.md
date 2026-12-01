# 📚 NOTATKI DO NAUKI - KARTKÓWKA: SYSTEMY LOGOWANIA I BAZY DANYCH

---

## 👤 1. POJĘCIA PODSTAWOWE

### **Logowanie (Authentication)**
- **Definicja**: Proces weryfikacji tożsamości użytkownika
- **Składnik**: Użytkownik podaje: `nazwa` + `hasło`
- **Cel**: Zweryfikować, czy użytkownik istnieje i zna swoje hasło

### **Baza danych (Database)**
- **Definicja**: Zbiór danych przechowywany na dysku
- **Użytkuje się ją do**: Przechowywania użytkowników, ich haseł, uprawnień
- **Silniki baz danych**: MySQL, MariaDB, PostgreSQL

---

## 🗄️ 2. BAZA DANYCH: K4T1_BAZA

### **Struktura bazy:**
```sql
CREATE DATABASE IF NOT EXISTS k4t1_baza;
USE k4t1_baza;
```

### **Tabela: `users`**
| Kolumna | Typ        | Opis                          |
|---------|------------|-------------------------------|
| `id`    | INT        | Numer identyfikacyjny (unikalny) |
| `name`  | VARCHAR(100)| Nazwa użytkownika           |
| `password`| VARCHAR(255)| Hasło użytkownika          |

### **Typy danych:**
- **INT** - liczba całkowita (np. ID: 1, 2, 3...)
- **VARCHAR(n)** - tekst o maksymalnej długości n znaków
- **AUTO_INCREMENT** - numeracja automatycznie zwiększana o 1 przy każdej nowej wpisie

---

## 📝 3. SKRYPTY SQL (SQL QUERY LANGUAGE)

### **Utworzenie bazy:**
```sql
CREATE DATABASE IF NOT EXISTS k4t1_baza;
```

### **Przełączenie się na bazę:**
```sql
USE k4t1_baza;
```

### **Utworzenie tabeli:**
```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    password VARCHAR(255) NOT NULL
);
```
- **`PRIMARY KEY`** - gwarantuje, że każdy użytkownik ma unikalny numer ID
- **`NOT NULL`** - kolumna nie może być pusta

### **Wstawienie danych:**
```sql
INSERT INTO users (name, password) 
VALUES ('admin', 'admin');
```
- `name = 'admin'` - nazwa użytkownika
- `password = 'admin'` - hasło

---

## 🐍 4. SKRYPT PHP: LOGOWANIE

### **Struktura skryptu:**

```php
<?php
session_start();              // Startuje sesję

if(isset($_SESSION['logged_in']) and $_SESSION['logged_in'] == True){
    Header("Location: ./panel.php");
    exit();
}

// Logika logowania...

?>

<!DOCTYPE html>
```

### **Każda część skryptu:**

| Część | Funkcja |
|-------|---------|
| `session_start()` | Inicjalizacja sesji (zachowuje dane między odświeżeniami) |
| `if(isset($_SESSION['logged_in']))` | Sprawdza, czy użytkownik już się zalogował |
| `Header("Location: ./panel.php")` | Przekierowanie do panelu po pomyślnym logowaniu |

---

## 📤 5. ZMIENNE PHP I DANE WCHODZĄCE (POST)

### **Dane z formularza:**
```php
$_SERVER["REQUEST_METHOD"] == "POST"
```
- Sprawdza, czy formularz był wysłany metodą POST

### **Pobieranie danych z formularza:**
```php
$name = $_POST["name"];      // Pobiera nazwę użytkownika
$pwd = $_POST["pwd"];        // Pobiera hasło
```
- **`$_POST`** - tablica zawierająca dane wysłane przez formularz

### **Ustawienie sesji:**
```php
$_SESSION['user'] = $name;   // Użytkownik zalogowany jako...
$_SESSION['logged_in'] = true; // Znakujemy, że jest zalogowany
```

---

## 🔐 6. KONTAKT Z BAZĄ DANYCH (MySQLi)

### **Połączenie z bazą danych:**
```php
mysqli_connect("127.0.0.1", "root", "", "k4t1_baza");
```

| Parametr | Opis                          |
|----------|-------------------------------|
| 1. adres IP | Adres serwera bazy (localhost = ten sam komputer) |
| 2. login    | `root` - domyślny użytkownik MySQL |
| 3. hasło   | `""` - puste (domyślnie)      |
| 4. nazwa bazy | `k4t1_baza` - nazwa bazy danych |

### **Zapytanie SQL:**
```php
$zapytanie = "SELECT * FROM users 
              WHERE name = '$name' AND password = '$pwd' LIMIT 1";
```

- **`SELECT *`** - wybiera wszystkie kolumny z tabeli
- **`FROM users`** - z tabeli `users`
- **`WHERE name = ...`** - filtruje po nazwie użytkownika
- **`AND password = ...`** - I filtrowanie po hasle
- **`LIMIT 1`** - bierzemy maksymalnie 1 wiersz (pierwszy pasujący)

### **Wykonanie zapytania:**
```php
mysqli_query($id_pol, $zapytanie);
```

---

## 🎯 7. PROCES LOGOWANIA KROK PO KROKU

1. **Użytkownik wypełnia formularz** → `name` + `pwd`
2. **PHP pobiera dane** → `$_POST["name"]`, `$_POST["pwd"]`
3. **Połączenie z bazą danych** → `mysqli_connect()`
4. **Wykonanie zapytania SQL** → sprawdza czy użytkownik istnieje
5. **Sprawdzenie wyniku** → jeśli znaleziono → ustaw sesję
6. **Przekierowanie** → do panelu.php

---

## 🔄 8. SESJE PHP (SESSIONS)

### **Co to jest?**
- Mechanizm PHP do przechowywania danych w przeglądarce użytkownika
- Dane są zapisywane na serwerze, ale przeglądarka je "pamięta"

### **Jak to działa?**
```php
// 1. Start sesji (pierwsze użycie $_SESSION)
session_start();

// 2. Ustawienie danych w sesji
$_SESSION['user'] = 'admin';
$_SESSION['logged_in'] = true;

// 3. Przekierowanie do panelu (użytkownik nadal zalogowany)
Header("Location: ./panel.php");
```

### **Struktura sesji:**
| Klucz | Opis |
|-------|------|
| `$_SESSION['user']` | Nazwa użytkownika zalogowanego |
| `$_SESSION['logged_in']` | Czy użytkownik jest zalogowany (true/false) |

---

## 🧩 9. HTML FORMULARZ LOGOWANIA

```html
<form method="POST">
    <label for="name">Nazwa</label>
    <input name="name" id="name" type="text">
    
    <label for="pwd">Password</label>
    <input name="pwd" id="pwd" type="text">
    
    <button>Lock In</button>
</form>
```

| Atrybut | Opis |
|---------|------|
| `method="POST"` | Dane wysyłane są w treści żądania (nie w URL) |
| `name="..."` | Nazwa pola (podłączona do PHP: `$_POST["name"]`) |
| `id="..."` | Unikalny identyfikator elementu HTML |

### **Ważna uwaga:**
- W oryginale formularz używa `type="text"` dla hasła! 
- **Powinien być** `type="password"` - wtedy klawiatura maskuje znaki (••••)

---

## ⚠️ 10. PROBLEMY I BEZPIECZEŃSTWO

### **Problem #1: SQL Injection**
```php
// NIEBEZPIECZNIE!
$zapytanie = "SELECT * FROM users WHERE name = '$name' AND password = '$pwd' LIMIT 1";
```
- Użytkownik może wpisać w formularzu: `' OR '1'='1` → zapytanie zostanie zmienione!
- **Rozwiązanie**: Prepared statements (PDO lub mysqli_prepare)

### **Problem #2: Nieschronienie haseł**
```php
// Hasła są przechowywane jako zwykły tekst!
INSERT INTO users VALUES ('admin', 'admin');
```
- Każdy może zobaczyć hasło w bazie danych
- **Rozwiązanie**: Hashowanie (bcrypt, MD5 - choć bcrypt jest lepszy)

### **Problem #3: Brak walidacji**
- Nie sprawdzamy, czy pole nie jest puste
- Nie sprawdzamy długości haseł
- Nie ma mechanizmu "zablokuj za 5 błędnych hasł"

---

## 💡 11. PODSUMOWANIE - KLUCZOWE POJĘCIA

| Termin | Definicja |
|--------|-----------|
| **PHP** | Język programowania serwerowy (obsługa formularzy, logika) |
| **MySQLi** | Rozszerzenie PHP do obsługi baz MySQL |
| **Sesja** | Mechanizm przechowywania danych użytkownika między odświeżeniami |
| **INSERT** | Wstawianie danych do bazy |
| **SELECT** | Wybieranie danych z bazy |
| **WHERE** | Filtrowanie danych w bazie |
| **LIMIT** | Ograniczenie liczby wyników zapytania |
| **$_POST** | Pobieranie danych z formularza wysłanego metodą POST |
| **$_SESSION** | Dostęp do danych sesji |

---

## 📖 12. PRZYKŁADOWE PYTANIA KARTKOWKOWE

### **Pytanie 1:** Co oznacza `session_start()`?
- **Odpowiedź:** Inicjuje sesję PHP, która pozwala na przechowywanie danych użytkownika między odświeżeniami strony

### **Pytanie 2:** Jaka jest rola zmiennej `$id_pol`?
- **Odpowiedź:** Jest to obiekt połączenia z bazą danych MySQL (powrót z mysqli_connect())

### **Pytanie 3:** Co robi `LIMIT 1` w zapytaniu SQL?
- **Odpowiedź:** Ogranicza wynik zapytania do maksymalnie 1 wiersza

### **Pytanie 4:** Jak ustawić, że użytkownik jest zalogowany w sesji?
- **Odpowiedź:** `$_SESSION['logged_in'] = true;`

### **Pytanie 5:** Co oznacza `$name = $_POST["name"];`?
- **Odpowiedź:** Pobiera wartość wpisaną przez użytkownika w polu "name" z formularza POST

---

## ✅ 13. KONTROLA - SPRAWDZ WIEDZĘ!

1. [ ] Jak nazywa się tabela w bazie k4t1_baza?
2. [ ] Jaki typ danych ma pole `id` w tabeli users?
3. [ ] Co jest pierwsze: session_start() czy $_SESSION[]?
4. [ ] Co oznacza $_SERVER["REQUEST_METHOD"] == "POST"?
5. [ ] Jak wygląda zapytanie sprawdzające, czy użytkownik istnieje w bazie?

### **Odpowiedzi:**
1. `users` - tabela użytkowników
2. `INT AUTO_INCREMENT PRIMARY KEY` - numer ID, automatycznie zwiększany
3. Najpierw `session_start()`, potem można używać $_SESSION[]
4. Sprawdza, czy formularz został wysłany metodą POST
5. `$zapytanie = "SELECT * FROM users WHERE name = '$name' AND password = '$pwd' LIMIT 1";`

---

## 📞 14. KONTAKT Z SERWERE M (LOCALHOST)

```php
mysqli_connect("127.0.0.1", "root", "", "k4t1_baza");
```

| Wersja | Opis |
|--------|------|
| `127.0.0.1` | Adres IP komputera lokalnego (localhost) |
| `root` | Domyślny użytkownik MySQL |
| `` (puste) | Puste hasło dla roota |
| `k4t1_baza` | Nazwa bazy danych |

---

**Powodzenia na kartkówce! 🎯**