def menu():
    global balance
    global User_Pin2
    print (f"Welcome ",User_Name," to Riaans Bank. Chose an option:")
    print ("1. For Checking Balance ")   
    print("2. For Depositing Money")
    print("3. For  Withrawing Money    ") 
    print("4. Exit")
    n=int(input(f"Enter Your Choice: "))
    if n == 1:
        Pin=int(input("Enter Your Pin: "))
        if Pin == User_Pin2:
            print("Your Balance Is Rs.",balance)
            menu()
        else:
            print("incorrect Pin")
            menu()
    elif n== 2: 
        Pin = int(input("Enter Your Pin: "))
        if Pin == User_Pin2:
            A=int(input("How Much Money Do You Want To Deposit: "))
            print("Your Balnce Is Now Rs.",balance + A)
            balance=balance+A
            menu()
        else:
            print("Incorrect Pin")
            menu()
    elif n==3:
        l=int(input("How Much Do You Want To Withraw: "))
        print("You Have Withrawed",l,"Now Your Balance Is",balance - l)
        balance = balance - l
        menu()
    elif n==4:
        print("Thank you For Banking With Us")
        exit()
    else:
        print (f"Incorrect Selection. Try again")
        menu()
     

def setup_pin():
    global User_Pin2
    User_pin1=int(input("Setup A Four Digit Pin number: "))
    User_Pin2=int(input(f"Re-enter Your Four Digit Pin number: "))
    if User_pin1 == User_Pin2 and User_pin1 and User_Pin2 >= 1000 and User_pin1 and User_Pin2 <= 9999:
        menu()
    else:
        print("Pins Dont Match Or Are Not 4 Digit Numbers, Try Again: ")
        setup_pin()
    

balance = 10000
User_Pin2=0
User_Name=str(input("Enter Your name: "))
setup_pin()  