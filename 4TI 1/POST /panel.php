<?php
if($_SERVER["REQUEST_METHOD"] == "POST") {
    $login = $_POST['login'];
    $haslo = $_POST['haslo'];
    
    if($login == "admin" && $haslo == "admin") {
        echo "Zalogowano pomyślnie!";
    } else {
        header("Location: post.php");
        exit();
    }
} else {
    header("Location: post.php");
    exit();
}
?>


<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Panel</title>
</head>
<body>
    <h1>Witaj w panelu</h1>

</body>
</html>
