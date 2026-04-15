<?php
class DataUser {
    public function getData($id) {
        echo "Ambil data user $id dari server...\n";
        sleep(1); // simulasi berat
        return "Data User $id";
    }
}

// UBAH DATA DI SINI
$requests = [1, 1, 1, 1, 1];

$data = new DataUser();

foreach ($requests as $id) {
    echo $data->getData($id) . "\n";
}
?>
