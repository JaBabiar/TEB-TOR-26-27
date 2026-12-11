<?php
if (isset($_GET['q']) && !empty($_GET['q'])) {
    $id_pol = mysqli_connect('localhost', 'root', '', 'employees');
    $q = $_GET['q'];
    $zapytanie = "SELECT * FROM titles WHERE title LIKE '%$q%' LIMIT 100";
    echo "<h1>Wyniki wyszukiwania dla: $q</h1>";
    $wynik = mysqli_query($id_pol, $zapytanie);
} else {
    Header("Location: get.php");
    exit();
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

    <form action="" method="get">
        <label for="q">Wyszukaj:</label>
        <input type="text" name="q" id="q" value="<?php
            if (isset($_GET['q'])) {
                echo $_GET['q'];
            }
        ?>">

        <button type="submit">Wyszukaj</button>
    </form>


    <table>
        <th>
            <tr>
                <th>emp_no</th>
                <th>title</th>
                <th>from_date</th>
                <th>to_date</th>
            </tr>
        </th>
        <?php
        if (isset($wynik)) {
            while($row = mysqli_fetch_assoc($wynik)) {
                echo "<tr>";
                echo "<td>" . $row['emp_no'] . "</td>";
                echo "<td>" . $row['title'] . "</td>";
                echo "<td>" . $row['from_date'] . "</td>";
                echo "<td>" . $row['to_date'] . "</td>";
                echo "</tr>";
            }
        }
        ?>
    </table>
</body>
</html>
