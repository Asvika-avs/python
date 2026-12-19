def fp():
    num1=int(input())
    num2=int(input())
    sum=0
    total=0
    for i in range(1,num1+1):
        if(num1%i==0):
            sum+=i
    final1=sum/num1
    for i in range(1,num2+1):
        if(num2%i==0):
            total+=i
    final2=total/num2
    if(final1==final2):
        print("Friendly pair")
    else:
        print("Not friendly pair")
#fp()

def numseries():
    n=int(input())
    a=4
    for i in range(n):
        print(a)
        a=a+(i+1)*(i+1)
#numseries()

def tempature():
    n = int(input("Enter the number of items\n"))
    t = float(input("Enter the single item heating time\n"))
    if n == 1:
        time = t
        print("The recommended heating time is ",  time)
    elif n == 2:
        time = t * 1.5
        print("The recommended heating time is ",  time)
    elif n == 3:
        time = t * 2
        print("The recommended heating time is ",  time)
    else:
        print("Number of items is more")
#tempature()
def palindrome():
    n = int(input())

    original = n
    rev = 0

    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10

    if original == rev:
        print("Palindrome")
    else:
        print("Not a Palindrome")
#palindrome()

def mongo():
    r = int(input())
    c = int(input())
    n = int(input())
    col = (n - 1) // r + 1
    if col == 2 or col == c - 1:
        print("It is a mango tree")
    else:
        print("It is not a mango tree")
#mongo()

def mango1():
    r=int(input())
    c=int(input())
    n=int(input())
    tot=r*c
    
    if(n%5==2 or n>(tot-r)):
        print("mango tree")
    else:
        print("Not a mango tree")
#mango1()

def strong():
    num=int(input())
    temp=num
    sum=0
    while(num>0):
        dig=num%10
        fact=1
        for i in range(1,dig+1):
            fact=fact*i
        sum+=fact
        num=num//10
    if(sum==temp):
        print("Strong number")
    else:
        print("Not a strong number")
#strong()

def automorphic():
    n = int(input("Enter a number: "))
    square = n * n
    temp = n
    count = 0
    while temp > 0:
        count = count + 1
        temp = temp // 10
    if square % (10 ** count) == n:
        print("Automorphic Number")
    else:
        print("Not an Automorphic Number")
#automorphic()

def array():
    size=int(input())
    list=[]
    for i in range(0,size):
        list.append(int(input()))
    print(list)
    for i in list[::-1]:
        print(i)
#array()

def maxmin():
    size=int(input())
    list=[]
    for i in range(0,size):
        list.append(int(input()))
    print(list)
    max=list[0]
    for i in list:
        if(max < i):
            max=i
    print(max)
#maxmin()
                    


                    



    
    
    
    
    
