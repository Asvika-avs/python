"""def sum(a,b):
    add=a+b
    print(add)
#sum(5,10)

def sum1():
    a=int(input())
    b=int(input())
    return(a+b)
#r=sum1()
#print(r)

def neon():
    n=int(input())
    sq=n*n
    a=sq%10
    b=sq//10
    total=a+b
    if(n==total):
        return("neon number")
    else:
        return("Not a neon number")
#r=neon()
#print(r)

def sum2(*args):
    result=sum(args)
    print(result)
    
#sum2(10,20,40)

def sum3(a,b=6):
    result=a+b
    print(result)
#sum3(4)

def duplicate(*args):
    for i in range(len(args)):
        for j in range(i+1, len(args)):
            if args[i] == args[j]:
                print(args[i])
                

duplicate(12, 12, 44, 55, 55)"""
#hw
#1.PYRAMID PATTERN OF NUMBERS 

def pyramid():
    t=int(input())
    for i in range(t):
        n=int(input())
        for j in range(n):
            for k in range(n-j-1):
                print(" ",end=" ")
            for l in range(j+1):
                print(j+1,end=" ")
            print()

#pyramid()


#2.MAX DIVISORS IN RANGE 1 TO 10
def div():
    n=int(input())
    large=1
    
    for i in range(1,11):
        if n%i==0:
            if i>large:
                large=i
    print(large)
    
#div()

def end239():
    t=int(input())
    for i in range(t):
        l,r=map(int,input().split())
        count=0
        for j in range(l,r+1):
            if j%10 ==2 or j%10==3 or j%10==9:
                count+=1
        print(count)
#end239()
            
print()

def factorial():
    t=int(input())
    for i in range(t):
        n=int(input())
        fact=1
        for j in range(1,n+1):
            fact=fact*j
        print(fact)
#factorial()

def right_t():
    n = int(input())

    for i in range(1, n + 1):
        for j in range(1, i + 1):
            if j == 1 or j == i or i == n:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
#right_t()
