<?php
class Character {
    private $symbol;
    private $font;
    private $size;

    public function __construct($symbol, $font, $size) {
        $this->symbol = $symbol;
        $this->font = $font;
        $this->size = $size;
        echo "Object created for: {$symbol}\n";
    }

    public function display() {
        echo "{$this->symbol} {$this->font} {$this->size}\n";
    }
}

// Demo
$text = "AABBA";

foreach (str_split($text) as $char) {
    $ch = new Character($char, "Arial", 12);
    $ch->display();
}
?>