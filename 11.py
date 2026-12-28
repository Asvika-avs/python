'''
class Details:
    name=" "
    rollno=0
    department=" "
    mobile_number=0
    def mark(self):
        print("name:",self.name)
        print("rollno:",self.rollno)
        print("Department:",self.department)
        print("Phone number:",self.mobile_number)
s1=Details()    
s2=Details()
s3=Details()

s1.name = "Asvi"
s1.rollno = 101
s1.department = "AI & DS"
s1.mobile_number = 9876543210

s2.name = input("Enter ur name:")
s2.rollno = 102
s2.department = "AI & DS"
s2.mobile_number = 9876543211

s3.name = "damas"
s3.rollno = 103
s3.department = "AI & DS"
s3.mobile_number=3214561928


s1.mark()
s2.mark()
s3.mark()
'''
'''
class Detail:

    def __init__(self, n, r):
        self.name = n
        self.rollno = r

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.rollno)


s1 = Detail("DD", 1)
s2 = Detail("asvi", 2)

s1.display()
s2.display()
'''

import copy
class Detail:
    name=""
    rollno=0
    def __init__(self,n,r):
        self.name=n
        self.rollno=r
s1=Detail("DD",22)
s2=copy.copy(s1)
print(s1.name,s1.rollno)
print(s2.name,s2.rollno)


