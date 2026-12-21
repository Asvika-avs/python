
def neon():
    n=int(input())
    sq=n*n
    a=sq%10
    b=sq//10
    total=a+b
    if(n==total):
        print("neon number")
    else:
        print("Not a neon number")
#neon()


def d2():
    row=int(input())
    col=int(input())
    list=[]
    trans=[]
    for i in range(row):
        r=[]
        for j in range(col):
            r.append(int(input()))
        list.append(r)
        
        
    print(list)
    for i in range(col):
        r=[]
        for j in range(row):
            r.append(list[j][i])
        trans.append(r)
    print(trans)
#d2()



def mangotree():
    row = int(input())
    col = int(input())
    t = int(input())
    temp=1

    list = []
    trans = []

    for i in range(row):
        r = []
        for j in range(col):
            r.append(temp)
            temp+=1
        list.append(r)

    for i in range(col):
        r = []
        for j in range(row):
            r.append(list[j][i])
        trans.append(r)

    print(trans)

    if t in trans[1] or t in trans[col-2]:
        print("Mango tree")
    else:
        print("not a mango tree")

#mangotree()

def matrix_add_sub():
    row=int(input())
    col=int(input())
    list1=[]
    list2=[]
    for i in range(row):
        r=[]
        for j in range(col):
            r.append(int(input()))
        list1.append(r)
    
    for i in range(row):
        r=[]
        for j in range(col):
            r.append(int(input()))
        list2.append(r)
    
    add=[]
    sub=[]
    for i in range(row):
        r1=[]
        r2=[]
        for j in range(col):
            r1.append(list1[i][j]+list2[i][j])
            r2.append(list1[i][j]-list2[i][j])
        add.append(r1)
        sub.append(r2)
    print(add)
    print(sub)
#matrix_add_sub()























