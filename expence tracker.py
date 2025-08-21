

import os

file = "expense.txt"

def add():
    name = input("enter the name : ")
    amount = int(input("enter the amount : "))

    with open(file,"a") as f :
        f.write(f"{name},{amount}")
        print("amount added done ")

def view():
    if not os.path.exist(file):
        print("expence not found")
        return
    
    print(" Expence list ")
    print("s.no | name | amount")
    print("_" * 30)

    with open(file,"r") as f :
        for i,line in enumerate(f,start=1):
            name,amount = line.strip().split(",") 

            print(f"{i<4} | {name :<13} | {amount}")
            print("_" *30)

def total():
    if not os.path.exists(file):
        print("no file found")
        return
    
    t = 0
    with open(file,"r") as f:
        for line in f:
            amount = line.strip().split(",")
            t+=float(amount)
        print(f"total expence : {t}")


while True:
    print("exopence tracker")
    print("1. add expence :")
    print("2. view expencee")
    print("3. total expence")
    print("4  exit  :")

    ch = int(input("enter your choice"))
      
    if ch ==1:
        add()
    elif ch ==2:
        view()
    elif ch ==3:
        total()
    elif ch ==4:
        print("exit...")
        break
    else:
        print("invalid input")