# Coding Exercise
# 1) Create a function that accepts the following sentences and returns the
# corresponding encoded message:
# Input: pleased to meet you
# Output: easedplay otay eetmay ouyay
# Input: how much does it cost
# Output: owhay uchmay oesday ityay ostcay
# Input: i would rather be at the beach
# Output: iyay ouldway atherray ebay atyay ethay eachbay
# Input: a tree whose elements have at most two children is called a binary
# tree
# Output: ayay eetray osewhay elementsyay avehay atyay ostmay otway ildrenchay
# isyay alledcay ayay inarybay eetray


# 2) Update the function to match the letter casing of the original sentence with the
# encoded sentence. For example, if the word“Pig” is passed, then “Igpay”
# should be returned. If the word“LATIN” is passed then “ ATINLAY” should be
# returned.
# Input: Pleased to meet you
# Output: Easedplay otay eetmay ouyay
# Input: Do you speak Pig Latin
# Output: Oday ouyay eakspay Igpay Atinlay
# Input: Time flies when you are having fun
# Output: Imetay iesflay enwhay ouyay areyay avinghay unfay
# Input: A tree whose elements have at most two children is called a BINARY
# TREE
# Output: Ayay eetray osewhay elementsyay avehay atyay ostmay otway ildrenchay
# isyay alledcay ayay INARYBAY EETRAY


class Ex12:

    vowels = frozenset("aeiou")

    def _yay(self, word: str) -> str:

        for i, char in enumerate(word):
            if word[0].lower() not in self.vowels:
                if char.lower() in self.vowels:
                    return word[i:] + word[:i] + "ay"
            else:
                return word + "yay"

    def _upper_check(self, case_map, word):
        new_s = ""
        for k, char in enumerate(word):
            if k in case_map:
                if case_map[k]:
                    new_s = new_s + char.upper()
                else:
                    new_s = new_s + char
            else:
                new_s = new_s + char

        return new_s

    def encoded_language(self, sentence: str) -> str:
        words_list = sentence.split(" ")
        for i, word in enumerate(words_list):
            words_list[i] = self._yay(word)
        return " ".join(words_list)

    def encoded_language_casing(self, sentence: str) -> str:
        words_list = sentence.split(" ")
        for i, word in enumerate(words_list):
            words_list[i] = self._yay(word)
            if word.istitle():
                words_list[i] = words_list[i].title()
            elif word.isupper():

                words_list[i] = words_list[i].upper()

        return " ".join(words_list)

    def _upperize(self, case_map, orig_word: str, word):
        if len(orig_word) == 1:
            return self._single_len_checker(orig_word, word)
        else:
            # check the first character
            if (
                orig_word.isupper()
            ):  # if it is all upper, then make sure the last added letters are upper too
                return word.upper()
            else:  # Make the letter upper according to case_map values for a given position
                return self._upper_check(case_map, word)

    def _single_len_checker(self, orig_word, word):
        if orig_word.isupper() or orig_word.istitle():
            return word.title()
        else:
            return word

    def _has_vowels(self, word: str):
        vowels_map = dict.fromkeys(self.vowels, 0)
        for char in word:
            if char in self.vowels:
                vowels_map[char] += 1

        return sum(list(vowels_map.values())) != 0

    def _has_vowels_from_stupid_claude(self, word: str):
        return any(char in self.vowels for char in word.lower())

    def encoded_language_general(self, sentence: str) -> str:
        """More general approach where not only title or all upper case are
        considered, but also circumstances where the upper case can be in the middle of the
        word.
        Example: cIaO should map into iAoCay. The position where the letter was upper case is preserved
        """

        words_list = sentence.split(" ")

        # loop across each word of the sentence
        for i, orig_word in enumerate(words_list):
            # Create a dictionary that keeps track of the index and case of the letter at that index in the original word
            case_map = {}

            # loop across each letter in the word
            for j, char in enumerate(orig_word):
                case_map[j] = char.isupper()

            # #apply the original transformation, this modifies the original s_list
            if self._has_vowels(
                orig_word
            ):  # The decision is that if there is a word with no vowles, we do not modify it.
                words_list[i] = self._yay(orig_word.lower())

                # Apply the main logic
                new_word = self._upperize(case_map, orig_word, words_list[i])
                words_list[i] = new_word  # Overwrite the new value

        return " ".join(words_list)


if __name__ == "__main__":

    ex = Ex12()
    sentence = (
        "A prr tree whose elEments have at moSt two children is called a BINARY TREE"
    )
    print(ex.encoded_language_general(sentence))
