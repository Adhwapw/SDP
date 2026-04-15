<?php
class Character {
    private $symbol; // intrinsic state

    public function __construct($symbol) {
        $this->symbol = $symbol;
        echo "Object created for: {$symbol}\n";
    }

    public function display($font, $size) { // extrinsic state
        echo "{$this->symbol} {$font} {$size}\n";
    }
}

class CharacterFactory {
    private static $pool = [];

    public static function getCharacter($char) {
        if (!isset(self::$pool[$char])) {
            self::$pool[$char] = new Character($char);
        }
        return self::$pool[$char];
    }

    public static function getTotalObjects() {
        return count(self::$pool);
    }
}

// Demo
$text = "AABBAccccaaA";

foreach (str_split($text) as $char) {
    $ch = CharacterFactory::getCharacter($char);
    $ch->display("Arial", 12);
}

echo "Total object: " . CharacterFactory::getTotalObjects() . "\n";
?>