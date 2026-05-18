import re

class Letter:
    def __init__(self, char: str):
        self.char = char

    def __str__(self):
        return self.char


class Punctuation:
    def __init__(self, char: str):
        self.char = char

    def __str__(self):
        return self.char


class Word:
    def __init__(self, word_str: str):
        self.letters = [Letter(char) for char in word_str]

    def __str__(self):
        return "".join(str(letter) for letter in self.letters)


class Sentence:
    def __init__(self, sentence_str: str):
        self.elements = []
        tokens = re.findall(r"\w+|[^\w\s]", sentence_str)
        for token in tokens:
            if re.match(r"[^\w\s]", token):
                self.elements.append(Punctuation(token))
            else:
                self.elements.append(Word(token))

    def __str__(self):
        res = ""
        for el in self.elements:
            if isinstance(el, Punctuation):
                res += str(el)
            else:
                res += (" " + str(el) if res else str(el))
        return res


class Text:
    def __init__(self, raw_text: str):
        self.sentences = []

        cleaned_string = re.sub(r'\s+', ' ', raw_text).strip()

        raw_sentences = re.split(r'(?<=[.!?])\s+', cleaned_string)

        for s_str in raw_sentences:
            if s_str:
                self.sentences.append(Sentence(s_str))

    def __str__(self):
        return " ".join(str(sentence) for sentence in self.sentences)

    def __eq__(self, other):
        if not isinstance(other, Text):
            return False
        return str(self) == str(other)

    def __lt__(self, other):
        return str(self) < str(other)


class SeaBoat:
    def __init__(self, name_str: str, passenger_capacity: int, engine_power: float, cargo_capacity: float,
                 build_year: int):
        if not isinstance(name_str, str) or not name_str.strip():
            raise ValueError("Назва човна має бути непорожнім рядком.")
        self.name = Text(name_str)

        if type(passenger_capacity) is not int or passenger_capacity < 0:
            raise ValueError("Місткість пасажирів має бути цілим невід'ємним числом.")

        if not isinstance(engine_power, (int, float)) or engine_power <= 0:
            raise ValueError("Потужність двигуна має бути числом більшим за нуль.")

        if not isinstance(cargo_capacity, (int, float)) or cargo_capacity < 0:
            raise ValueError("Вантажопідйомність має бути невід'ємним числом.")

        current_year = 2026
        if type(build_year) is not int or build_year < 1800 or build_year > current_year:
            raise ValueError(f"Рік виробництва має бути цілим числом від 1800 до {current_year}.")

        self.passenger_capacity = passenger_capacity
        self.engine_power = float(engine_power)
        self.cargo_capacity = float(cargo_capacity)
        self.build_year = build_year

    def __eq__(self, other):
        if not isinstance(other, SeaBoat):
            return False
        return (self.name == other.name and
                self.passenger_capacity == other.passenger_capacity and
                self.engine_power == other.engine_power and
                self.cargo_capacity == other.cargo_capacity and
                self.build_year == other.build_year)

    def __repr__(self):
        return f"[{self.name} рік={self.build_year}, потужність={self.engine_power} к.с., пасажири={self.passenger_capacity}]"
