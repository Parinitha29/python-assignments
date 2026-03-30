import random

class FlashCard:
    def __init__(self):
        self.fruits = {
            "Banana": "yellow",
            "Strawberries": "pink",
            "Watermelon": "green",
            "Orange": "orange",
            "Grapes": "purple"
        }

    def play(self):
        print("Welcome to fruit quiz")
        while True:
            fruit = random.choice(list(self.fruits.keys()))
            color = self.fruits[fruit]
            answer = input(f"What is the color of {fruit}? ").strip().lower()
            if answer == color:
                print("Correct answer")
            else:
                print("Wrong answer! Correct is:", color)
            cont = input("Enter 0, if you want to play again: ")
            if cont != '0':
                break

# Example usage
quiz = FlashCard()
quiz.play()