def jagged_list():
    row=int(input("Enter row:"))
    list=[]
    for i in range(row):
        col=int(input("Enter col:"))
        r=[]
        for j in range(col):
            r.append(int(input("value")))
        list.append(r)
    for i in range(row):
        for j in range(len(list[i])):
            print(list[i][j])
    print(list)
#jagged_list()

def split():
    str="Hai i am asvika"
    r = str.split( )
    print(r)
#split()

def reverse():
    str="Hai i am asvika"
    rev=" "
    for i in range(len(str)-1,-1,-1):
        rev=rev+str[i]
    print(rev)
#reverse()
        
def reverse1():
    str="Hai i am asvika"
    print(str[::-1])
#reverse1()

def map_fn():
    list1=list(map(int,input().split("$")))
    print(list1)
#map_fn()

def vowel_co():
    word1=input("Enter the string")
    list=word1.split()
    print(list)
    for word in list:
        count=0
        for ch in word:
            if ch.lower() in "aeiou":
                count+=1
        print(word,count)
#vowel_co()


def char():
    a=65
    b="a"
    print(ord(b))
    print(chr(a))
#char()

def vowel():
    str=input("Enter the string")
    a=ord(str)
    print(a)
vowel()    
