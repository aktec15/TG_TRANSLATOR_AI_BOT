# Задание №3
import requests
from collections import defaultdict
from translate import Translator
import ai

# Задание №5

class TextAnalysis():   
    
    # Задание №1
    memory = defaultdict(list)

    def __init__(self, text, owner):

        # Задание №2
        TextAnalysis.memory[owner].append(self)

        self.text = text
        self.translation = self.__translate(self.text, "ru", "en")

        # Задание №6
        self.response = self.get_answer(self.text)

    
    def get_answer(self, text):
        res = ai.gpt(text)
        return res

    def __translate(self, text, from_lang, to_lang):
        try:
            # Задание №4
            translator = Translator(from_lang=from_lang, to_lang=to_lang)
            translate = translator.translate(text)
            return translate
        except:
            return "Перевод не удался"
