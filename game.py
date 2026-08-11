import random

class ScoreBoard():
        def __init__(self):
            self.users_score=0
            self.computers_score=0

        def user(self):
            self.users_score+=1
        
        def computer(self):
            self.computers_score+=1

        def show(self):
            print(f"Score: {self.computers_score} : {self.users_score}")

        def save_to_file(self):
            with open('final_score.txt', 'w', encoding='utf-8') as file:
                file.write(f"Final score: {self.computers_score} : {self.users_score}")
        


variants={1: 'rock', 2: 'scissors', 3: 'paper', 0: "exit"}

score=ScoreBoard()

def users_turn():

    "Определяем выбор хода пользователя"

    global variants

    print()
    print("Menu: ")
    print("1 - rock")
    print("2 - scissors")
    print("3 - paper")
    print("0 - exit")
    print()


    #проверка корректности ввода
    try:
        users_choice=int(input("Your choice: "))
    except ValueError:
        print("Please enter a number")
        return users_turn()
            

    if users_choice not in [0, 1, 2, 3]:
        print("Please select a number from the menu")
        return users_turn()

    return variants.get(users_choice)
    

def computers_turn():

    "Определяем выбор хода компьюетра"

    computers_choice=random.choice(['scissors', 'paper', 'rock']) #выбор компьютера
    return computers_choice
    

def winner(comp, user):

    "Определение победителя раунда"
            

    if user=='exit': #выход
        score.show()
        score.save_to_file()
        exit()


    print()
    print("Computer   User")
    print(f'{comp} VS {user}') #вывод ходов для наглядности
    print()

    "Сверяем все ходы компьютера и пользователя и выявляем победителя раунда"

    if comp=="rock":
        if user=="scissors":
            score.computer()
            print("The winner is computer!")
            score.show()
            return
        
        if user=="paper":
            score.user()
            print("The winner is user!")
            score.show()
            return
        
        if user=="rock":
            print("Draw!")
            score.show()
            return
        

    if comp=="scissors":
        if user=="scissors":
            print("Draw!")
            score.show()
            return
        
        if user=="paper":
            score.computer()
            print("The winner is computer!")
            score.show()
            return
        
        if user=="rock":
            score.user()
            print("The winner is user!")
            score.show()
            return
        
            
    if comp=="paper":
        if user=="scissors":
            score.user()
            print("The winner is user!")
            score.show()
            return
        
        if user=="paper":
            print("Draw!")
            score.show()
            return
        
        if user=="rock":
            score.computer()
            print("The winner is computer!")
            score.show()
            return
        

while True:

    computers_choice=computers_turn()
    users_choice=users_turn()        
    winner(computers_choice, users_choice)