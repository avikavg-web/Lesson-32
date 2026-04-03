class Flashcard:
    def __init__(self, word, meaning):
        self.word = word
        self.meaning = meaning
    def __str__(self):
        return self.word + "( " + self.meaning + ")"

flash = []
print("Welcome to your flashcard")
while(True):
    word = input("What do you want your flashcard word to be? ")
    meaning = input("What is the meaning of your flashcard? ")

    flash.append(Flashcard(word, meaning))
    option = int(input("Do you want to add another flashcard. 0 to continue, 1 to stop"))
    if option:
        break

print("Your flashcards")

for i in flash:
    print(">", i)

    