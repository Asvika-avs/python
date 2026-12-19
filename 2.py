def discount():
    item1=float(input("Item1 price:"))
    item2=float(input("Item2 price:"))
    discount=int(input("discount:"))
    add=item1+item2
    print(add)
    result=add*discount/100
    saved=add-result
    print(saved)
    print(result)
#discount()

def midpoint():
    x1=int(input())
    y1=int(input())
    x2=int(input())
    y2=int(input())
    x_corr=(x1+x2)/2
    y_corr=(y1+y2)/2
    print("Binoy's house is located at (",x_corr,",",y_corr,")")
#midpoint()

def perimeter():
    l=int(input())
    b=int(input())
    length=(2*l)+(2*b)
    carpet=l*b
    print("Required length is ",length,"m")
    print("Required quality of carpet is ",carpet,"sqm")
#perimeter()

def profit():
    w = int(input())
    x = int(input())
    y = int(input())
    profit = (w * x) - (w * y) - 100   
    print(profit)
#profit()

def team_mets():
    total=int(input())
    teams=int(input())
    each_team=total//teams
    left=total%teams
    print("The number of students in each team is", each_team, "and left out is", left)
#team_mets()

#profit and loss
def profit_loss():
    x = float(input("Enter the price of a dozen mangoes :"))
    y = int(input("Enter the selling price of 1 mango :"))
    result=y*12
    if(x>result):
        loss=x-result
        print("Loss:Rs.",f"{loss:.2f}")
    elif(x==result):
        print("Equal")
    else:
        profit=result-x
        print("Profit:Rs.",f"{profit:.2f}")
#profit_loss()

#2.age 
def age():
    birth = int(input())
    now = int(input())
    cal=now-birth
    age=(100-birth)+now
    if(cal<0):
        print(age)
    else:
        print(age)
#age()
    
#3.fibonocci
def fibonocii():
    n=int(input())
    num1=0
    num2=1
    for i in range(0,n):
        print(num1)
        temp=num1+num2
        num1=num2
        num2=temp
 #fibonocii()   

#4.sum of numbers
def sum_of_number(): 
    num=int(input())
    sum=0
    while(num>0):
    
        digit=num%10
        sum=sum+digit
        num=num//10
    print(sum)
#sum_of_number()
