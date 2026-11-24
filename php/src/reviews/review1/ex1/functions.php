<?php
$order = [
    "name" => "Carmen Agulla",
    "address" => "rúa Nova, 23, Santiago de Compostela",
    "pedido" => [
        ["Description" => "Keyboard", "Price_of_unit" => 20, "Number_Of_Units" => 2],
        ["Description" => "Mouse", "Price_of_unit" => 12, "Number_Of_Units" => 4],
        ["Description" => "Screen", "Price_of_unit" => 130, "Number_Of_Units" => 1]
    ]
];

function showOrder($order)
{
    echo "name: " . $order["name"] . "<br>";
    echo "address: " . $order["address"] . "<br>";
    echo "Order: <br>";
    echo "<ul>";
    $total = 0;
    $total2 = 0;
    foreach ($order["pedido"] as $product) {
        echo "<li>" . $product["Number_Of_Units"] . " of " . $product["Description"] . "</li>";
        $total2 = $product["Number_Of_Units"] * $product["Price_of_unit"];
        $total += $total2;
    }
    // eu usei total 2 e total, pero pódese facer así tamen:
    // $total += $product["Number_Of_Units"] * $product["Price_of_unit"];

    echo "</ul>";
    echo "Total price: {$total} euros.";
}
