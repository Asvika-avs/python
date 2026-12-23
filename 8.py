def password_check():
    password = input("Enter password: ")
    upper = 0
    lower = 0
    digit = 0
    special = 0
    if len(password) >= 10:
        for ch in password:
            if ch.isupper():
                upper += 1
            elif ch.islower():
                lower += 1
            elif ch.isdigit():
                digit += 1
            else:
                special += 1
        if upper >= 1 and lower >= 1 and digit >= 2 and special >= 1:
            print("The password is accepted")
        else:
            
            if upper < 1:
                print("Use at least 1 uppercase letter")
            if lower < 1:
                print("Use at least 1 lowercase letter")
            if digit < 2:
                print("Enter at least 2 numbers")
            if special < 1:
                print("Use at least 1 special character")
    else:
        print("Password must contain at least 10 characters")
        print("Use at least 1 uppercase letter\n","Use at least 1 lowercase letter\n","Enter at least 2 numbers\n","Use at least 1 special character\n")
#password_check()

def set_fn():
    list=[1,3,4,3,2,5,2]
    print(set(list))
#set_fn()

def dictionary():
    str={"name":"Asvi","Age":20}
    print(str)
    str["Age"]=30
    print(str)
#dictionary()


def user_input1():
    str={}
    pairs=int(input())
    for i in range(pairs):
        key=input()
        value=input()
        str[key]=value
    print(str)
#user_input()


def user_input2():
    str={}
    stu=int(input("no of student:"))
    pairs=int(input("no of pairs:"))
    for i in range(stu):
        no_stu=input("stu")
        for j in range(pairs):
            
            key=input("key:")
            value=input("value:")
            str[no_stu][key]=value
    print(str)
#user_input2()



def pattern1():
    n=int(input())
    for i in range(1,n+1):
        for j in range(1,n+1):
            print("*",end=" ")
        print() 
#pattern1()


def pattern2():
    n=int(input())
    for i in range(1,n+1):
        for j in range(1,n+1):
            print(i,end=" ")
        print()
#pattern2()
            
def pattern3():
    n=int(input())
    for i in range(1,n+1):
        for j in range(1,n+1):
            print(j,end=" ")
        print()
#pattern3()

def pattern4():
    n=int(input())
    for i in range(1,n+1):
        for j in range(1,i+1):
            print("*",end=" ")
        print()
#pattern4()


def pattern():
    n = int(input())

    for i in range(1, n+1):
        print(" " * (i-1), (n-(i-1)) * "*")

    print()
#pattern()

def pattern1():
    
    n=int(input())

    for i in range(n):
        print("*" * n)
#pattern1()

def pattern2():

    n=int(input())

    for i in range(0,n):
        for j in range(0,i+1):
            print("*" ,end=" ")
        print()
pattern2()

def pattern3():
    n=int(input())

    for i in range(1,n+1):
        for j in range(0,i-1):
            print(" " ,end="")
        for k in range(0,(n-(i-1))):
            print("*" ,end="")
        print()
#pattern3()

def pattern4():
    n=int(input())

    for i in range(1,n+1):
        for j in range(0,n-i):
            print(" ",end="")
        for k in range(0,i):
            print("*",end="")
        print()
#pattern4()

def pattern5():

    n=int(input())

    for i in range(1,n+1):
        print("*" * i)
    for i in range(n-1,0,-1):
        print("*" * i)
    print()
#pattern5()

def pattern6():

    n=int(input())

    for i in range(n,0,-1):
        for j in range(1,i+1):
            print("*" ,end=" ")
        print()
#pattern6()

def pattern7():

    n=int(input())
    for i in range(n):
        print(" " * i, end="")
        print("*" *(n-i))
        
    for i in range(n-2,-1,-1):
        print(" " * i,end="")
        print("*" * (n-i))
    print()
#pattern7()
    










        
        
