"""
def vowels():
    str=input("Enter string:")
    vowel=0
    consonut=0
    numbers=0
    for ch in str:
        
        if ch in 'AEIOUaeio':
            vowel+=1
        elif ch in '0123456789':
            numbers+=1
        else:
            consonut+=1
            
    print("Vowels:",vowel)
    print("Numbers:",numbers)
    print("Consonut",consonut)
        
#vowels()

def details(**kargs):
    print(kargs)
details(Name="Asvi",Marks=50,Age=20)
    


def fact(num):
    if(num==1):
        return 1
    else:
        return num*fact(num-1)

#print(fact(5))


def fibo(num):
    if num==0:
        return 0
    if num==1:
        return 1
    else:
        return fibo(num-1)+fibo(num-2)
num=int(input())
for i in range(num):   
    print(fibo(i))
"""
