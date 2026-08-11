import random

while True:

    variants={1: 'rock', 2: 'scissors', 3: 'paper', 0: "exit"}


    def users_turn():

        "Определяем выбор хода пользователя"

        global variants

        print()
        print("Меню: ")
        print("1 - камень")
        print("2 - ножницы")
        print("3 - бумага")
        print("0 - выход")
        print()


        #проверка корректности ввода
        try:
            users_choice=int(input("Ваш выбор: "))
        except ValueError:
            print("Пожалуйста, введите число")
            return users_turn()
            

        if users_choice not in [0, 1, 2, 3]:
            print("Пожалуйста, выберите число из меню")
            return users_turn()

        return variants.get(users_choice)
    

    def computers_turn():

        "Определяем выбор хода компьюетра"

        global variants #импортируем в функцию доступные варианты выбора
        computers_choice=random.choice(['scissors', 'paper', 'rock']) #выбор компьютера
        return computers_choice
    

    def winner(comp, user):

        "Определение победителя раунда"
            

        if user=='exit': #выход
            exit()

        print()
        print("Computer   User")
        print(f'{comp} VS {user}') #вывод ходов для наглядности
        print()

        "Сверяем все ходы компьютера и пользователя и выявляем победителя раунда"

        if comp=="rock":
            if user=="scissors":
                return "The winner is computer!"
            if user=="paper":
                return "The winner is user!"
            if user=="rock":
                return "Draw!"

        if comp=="scissors":
            if user=="scissors":
                return "Draw!"
            if user=="paper":
                return "The winner is computer!"
            if user=="rock":
                return "The winner is user!"
            
        if comp=="paper":
            if user=="scissors":
                return "The winner is user!"
            if user=="paper":
                return "Draw!"
            if user=="rock":
                return "The winner is computer!"


    computers_choice=computers_turn()
    users_choice=users_turn()        
    print(winner(computers_choice, users_choice))

