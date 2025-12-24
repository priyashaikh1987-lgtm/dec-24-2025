import random
class fruit_quiz:
    def __init__(self):
        self.fruits = {"apple":"red","orange":"orange","pinapple":"yellow","watermellon":"red and green","banana":"yellow and black"}
    def quiz(self):
        while (True):
            fruit,color = random.choice(list(self.fruits.items()))
            print("what is the color of {}".format(fruit))
            user_answer = input()
            if (user_answer.lower()== color):
                print("correct")
            else:
                print("wrong")
            option = int(input("enter 0 if you want to play or enter 1 if you dont :"))
            if (option):
                break

print("welcome to fruit quiz")
f1 = fruit_quiz()
f1.quiz()