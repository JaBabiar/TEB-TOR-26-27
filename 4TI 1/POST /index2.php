<?php
if($_SERVER["REQUEST_METHOD"] == "POST") {
    $polaczenie = mysqli_connect('localhost', 'root', '', 'test');
    $email = $_POST['email'];
    $tresc = $_POST['tresc'];
    
    $zapytanie = "INSERT INTO formularz (email, tresc) VALUES ('$email', '$tresc')";   
    $wynik = mysqli_query($polaczenie, $zapytanie); 
}
?>


<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
        <form action="" method="POST">
            <label for="email">Email:</label>
            <input type="email" id="email" name="email" required>
            <br>
            <label for="tresc">Treść:</label>
            <textarea id="tresc" name="tresc" required></textarea>
            <br>
            <input type="submit" value="Wyślij">
        </form>
    <?php
    if($_SERVER["REQUEST_METHOD"] == "POST" && isset($wynik) && $wynik === true) {
        echo "Dane zostały zapisane w bazie danych.";
    } else {
        echo "Wystąpił błąd podczas zapisywania danych.";
    }
    ?>
</body>
</html>
