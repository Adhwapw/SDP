<?php
class DataUser {
    public function getData($id) {
        echo "Ambil data user $id dari server...\n";
        sleep(1); // simulasi berat
        return "Data User $id";
    }
}

class DataUserProxy {
    private $realData;
    private $cache = [];

    public function getData($id) {
        // kalau sudah ada di cache
        if (isset($this->cache[$id])) {
            echo "Ambil data user $id dari cache...\n";
            return $this->cache[$id];
        }

        // kalau belum, ambil dari server
        if ($this->realData == null) {
            $this->realData = new DataUser();
        }

        $result = $this->realData->getData($id);
        $this->cache[$id] = $result;

        return $result;
    }
}

// UBAH DATA DI SINI
$requests = [1, 1, 1, 1, 1];

$data = new DataUserProxy();

foreach ($requests as $id) {
    echo $data->getData($id) . "\n";
}
?>