<!---localhost\?Input_name=input_value&Input_name2=input_value2 -->



<!DOCTYPE html>
<html lang="pl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
    <form action="./wyszukaj.php" method="get">
        <label for="q">Wyszukaj:</label>
        <input type="text" name="q" id="q" value="<?php
            if (isset($_GET['q'])) {
                echo $_GET['q'];
            }
        ?>">

        <button type="submit">Wyszukaj</button>
    </form>
</body>
</html>
