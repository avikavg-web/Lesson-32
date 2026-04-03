import random

class FruitQuiz:
    def __init__(self):
        self.fruits = {"Apple": "Red", "Banana":"Yellow", "Orange":"Orange", "Grapes":"Green"}

    def quiz(self):
        while(True):
            fruit, color = random.choice(list(self.fruits.items()))
            useranswer = input(f"What is the color of {fruit} ")
            print(useranswer)
            if useranswer == color:
                print("Correct answer")
            else:
                print("Wrong answer")

            option = input("Would you like to play again: ")
            if option:
                break

print("Welcome to the fruit quiz")
fq = FruitQuiz()
fq.quiz()


