from spellchecker import SpellChecker as LibSpellChecker  # real library class

class MySpellChecker:
    def __init__(self):
        self.spell = LibSpellChecker()  # use the actual library's SpellChecker

    def correct_text(self, text):
        words = text.split()
        corrected_words = []
        for word in words:
            corrected_word = self.spell.correction(word)
            if corrected_word != word.lower():
                print(f"Correcting word: '{word}' to '{corrected_word}'")
                corrected_words.append(corrected_word)
            else:
                corrected_words.append(word)
        return ' '.join(corrected_words)

    def run(self):
        print("\n --Spell Checker---")
        while True:
            text = input('Enter text to correct or type "exit" to quit: ')
            if text.lower() == 'exit':
                print('closing the program...')
                break
            else:
                corrected_text = self.correct_text(text)
                print(f'Corrected text: {corrected_text}')


if __name__ == "__main__":
    spell_checker = MySpellChecker()
    spell_checker.run()
