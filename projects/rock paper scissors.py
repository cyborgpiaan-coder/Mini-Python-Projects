import random
Computer=["Stone"," Paper", "Scissors"]
Computer_Score=0
User_Score=0
while True:
    User=input("Welcome To Stone -- Paper -- Scissors Game Press Stop To End The Game: ")
    Com=random.choice(Computer)
    if Com == User:
        print("Its A Tie :/")
    elif User == "Paper" and Com == "Stone":
        print("User Wins!!!!!!!")
        User_Score+=1
    elif  User == "Stone" and   Com == "Scissors":
        print("User Won Yay!!!!!!")
        User_Score+=1
    elif User =="Scissors" and Com == "Paper":
        print("User Won Yay!!!!!!")
        User_Score+=1
    elif User == "Paper" and Com =="Scissors":
        print("Computer Won >:(")
        Computer_Score +=1
    elif User == "Stone" and Com =="Paper":
        print("Computer Won >:(")
        Computer_Score +=1
    elif User == "Scissors" and Com == "Rock":
        print("Computer Won >:(")
        Computer_Score +=1
    else:
        print("Thanks For Playing")
        print(User_Score)
        print(Computer_Score)
        break