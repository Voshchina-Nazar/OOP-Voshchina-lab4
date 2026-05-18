from clas import *
import unittest


class TestSeaBoat(unittest.TestCase):
    def test_valid_creation(self):
        boat = SeaBoat("Wave", 6, 200.0, 800.0, 2015)
        self.assertEqual(str(boat.name), "Wave")
        self.assertEqual(boat.passenger_capacity, 6)
        self.assertEqual(boat.engine_power, 200.0)
        self.assertEqual(boat.cargo_capacity, 800.0)
        self.assertEqual(boat.build_year, 2015)

    def test_invalid_passenger_capacity(self):
        with self.assertRaises(ValueError):
            SeaBoat("Wave", -5, 200.0, 800.0, 2015)
        with self.assertRaises(ValueError):
            SeaBoat("Wave", 5.5, 200.0, 800.0, 2015)

    def test_invalid_engine_power(self):
        with self.assertRaises(ValueError):
            SeaBoat("Wave", 6, 0, 800.0, 2015)
        with self.assertRaises(ValueError):
            SeaBoat("Wave", 6, -150.0, 800.0, 2015)

    def test_invalid_cargo_capacity(self):
        with self.assertRaises(ValueError):
            SeaBoat("Wave", 6, 200.0, -500.0, 2015)

    def test_invalid_build_year(self):
        current_year = 2026
        with self.assertRaises(ValueError):
            SeaBoat("Wave", 6, 200.0, 800.0, 1799)
        with self.assertRaises(ValueError):
            SeaBoat("Wave", 6, 200.0, 800.0, current_year + 1)

    def test_equality_method(self):
        boat1 = SeaBoat("Wave", 6, 200.0, 800.0, 2015)
        boat2 = SeaBoat("Wave", 6, 200.0, 800.0, 2015)
        boat3 = SeaBoat("Titan", 50, 1000.0, 5000.0, 2010)

        self.assertEqual(boat1, boat2)
        self.assertNotEqual(boat1, boat3)

    def test_sorting_logic(self):
        b1 = SeaBoat("Catcher", 4, 150.0, 500.0, 2015)
        b2 = SeaBoat("Wave", 6, 200.0, 800.0, 2015)
        b3 = SeaBoat("Explorer", 12, 300.0, 1200.0, 2020)

        boats = [b1, b3, b2]
        boats.sort(key=lambda x: (x.build_year, -x.engine_power))

        # Очікуваний результат: Wave, Catcher, Explorer
        self.assertEqual(str(boats[0].name), "Wave")
        self.assertEqual(str(boats[1].name), "Catcher")
        self.assertEqual(str(boats[2].name), "Explorer")


class TestTextComposition(unittest.TestCase):
    def test_text_cleaning_tabs_and_spaces(self):
        raw_text = "Black\t\tPearl   \t."
        text = Text(raw_text)
        self.assertEqual(str(text), "Black Pearl.")

    def test_sentence_parsing_words_and_punctuation(self):
        sentence = Sentence("Hello, world!")
        self.assertEqual(len(sentence.elements), 4)
        self.assertIsInstance(sentence.elements[1], Punctuation)
        self.assertEqual(sentence.elements[1].char, ",")

    def test_word_and_letter_creation(self):
        word = Word("Boat")
        self.assertEqual(len(word.letters), 4)
        self.assertEqual(word.letters[0].char, "B")

    def test_empty_and_whitespace_only_text(self):
        text1 = Text("")
        text2 = Text("   \t  \n \t   ")
        self.assertEqual(len(text1.sentences), 0)
        self.assertEqual(len(text2.sentences), 0)

    def test_multiple_consecutive_punctuations(self):
        sentence = Sentence("Wait!!!")
        self.assertEqual(len(sentence.elements), 4)
        self.assertEqual(str(sentence.elements[1]), "!")
        self.assertEqual(str(sentence.elements[2]), "!")

    def test_name_equality_magic_method(self):
        boat1 = SeaBoat("Wave!", 6, 200.0, 800.0, 2015)
        boat2 = SeaBoat("Wave \t  !", 10, 300.0, 1200.0, 2018)
        self.assertTrue(boat1.name == boat2.name)

    def test_name_less_than_magic_method(self):
        boat1 = SeaBoat("Aurora", 10, 150.0, 800.0, 2015)
        boat2 = SeaBoat("Zenith", 12, 200.0, 1000.0, 2020)

        self.assertTrue(boat1.name < boat2.name)


if __name__ == "__main__":
    unittest.main()