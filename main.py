from functools import reduce 
menu = ''' 
        1.Addition
        2.Subtraction
        3.Multiplication
        4.Division
        5.Modulus
        6.Square root 
        7.exponentation   
        8.Exit
        '''

def addition():
    num_list = []
    num = int(input("Enter the no of numbers to be operated : "))
    for i in range(0,num):
        n = int(input(f"Enter the nmber {i+1} :"))
        num_list.append(n)
    print(f"the addition is {sum(num_list)}")

def subtraction():
    num_list = []
    num = int(input("Enter the no.of numbers to operate : "))
    for i in range(0,num):
        n = int(input(f"Enter the numbers {i+1} : "))
        num_list.append(n)
        sub = lambda a,b:a-b
        print(reduce(sub , num_list))

def Multiplication():
    num_list = []
    num = int(input("Enter the no.of numbers to operate : "))
    for i in range(0,num):
        n = int(input(f"Enter the number {i+1} : "))
        num_list.append(n)        
        mul = lambda a,b:a*b
    print(reduce(mul , num_list))

def Division():
    num_list = []
    num = int(input("Enter the no.of numbers to operate : "))
    for i in range(0,num):
        n = int(input(f"Enter the number {i+1} : "))
        num_list.append(n)
        div = lambda a,b:a/b
    print(reduce(div , num_list))

def Modulus():
    num_1 = int(input("Entrer the first number : "))
    num_2 = int(input("Enter the second number : "))
    print(num_1 % num_2)

def Squareroot():
    n = float(input("Enter the number : "))
    print(n**0.5)

def exponentation():
    num = int(input("Enter the number to exponentation : "))
    n = int(input("Enter the number : "))
    print(n**num)

def menu_show():
    while True:
        print(menu)
        open = int(input("Enter the number to open : "))
        if open == 1:
            addition()
        elif open == 2:
            subtraction()
        elif open == 3:
            Multiplication()
        elif open == 4:
            Division()
        elif open == 5:
            Modulus()
        elif open == 7:
            exponentation()
        elif open == 6:
            Squareroot()
        elif open == 8:
            Exit()

def Exit():
    print("Hope you are helped by this app")
    print("Thankyou!! visit again.")

menu_show()