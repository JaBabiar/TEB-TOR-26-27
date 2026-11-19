## Laczenie z baza danych 

```php
$id_pol = mysqli_connect("host", "uname", "pwd", "dbname");

// Zwraca id polaczenia albo FALSE

```

## Tworzenie zapytania 
```php
$zapytanie = "zapytanie w SQL"
$wynik = mysqli_query($id_pol, $zapytanie);

// zwraca wynik jako pojedyńczy rzad z bazy lub NULL
```
## Pobranie wyniku zapytania oraz wypisanie
### Wersja 1
```php
<?php
while($row=mysqli_fetch_assoc($wynik)):
?>
<div>
    /// Wypisanie za pomoca echo lub <?= ?>


</div>
<?php endwhile;?>
```

### Wersja 2
```php
<?php
while($row=mysqli_fetch_assoc($wynik)){
    echo "<div>";
    echo $row['cos'];
    echo "</div>";
}

```

## Wymagane składnie SQL 

```sql
SELECT * FROM tabela WHERE kolumna = $zmienna OR (kolumna = $zmienna AND kolumna = $zmienna);
// z ograniczeniem

SELECT * FROM tabela LIMIT 25


```