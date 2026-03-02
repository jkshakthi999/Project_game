import random
print("Welcome to Ultimate Number Guessing Game!")
while True:
    print("Select Difficulty:")
    print("1.Easy (10 chances)")
    print("2.Medium (7 chances)")
    print("3.Hard (5 chances)")
    level = input("Enter 1, 2 or 3: ")
    if level=="1":
        chances=10
    elif level=="2":
        chances=7
    else:
        chances=5
    number=random.randint(1, 100)
    score=chances * 10
    print("I have selected a number between 1 and 100")
    print("You have",chances,"chances!")
    for i in range(chances):
        guess=int(input("Enter your guess: "))
        difference=abs(number-guess)
        if guess==number:
            print("BOOM! You guessed it right!")
            print("Your score:",score)
            break
        if difference<=5:
            print("Very Very Close!")
        elif difference <=10:
            print("Close!")
        elif difference <= 20:
            print("Not too far!")
        else:
            print("Very Far!")
        score -=10
        print("Chances left:", chances-i-1)

    else:
        print("Game Over!")
        print("The correct number was:", number)

   
