class student:

TOTAL_FEE = 9000

def __init__(self. sid, name, m1, m2, m3, birth_Year,fee_paid):

Self.sid: sid

Self.name: name

Self. m1: m1

Self.m2 =m2

Self.m3= m3

Self.birth_Year = birth_Year

Self.fee_paid: fee_paid

def calculate_average (self):

avg = (self.m1 + self.m₂ + self. m3)/3

Print ("Average Marks:", avg)

def calculate_CGPA(self )

avg = (self.m1+ self.m₂ +self.m3)/3

CGPA: avg/10

Print("CGPA:", CGPA)

def Calculate_age (self):

age = 2026_self.birth_Year -Sell. birth-Year 11 2026-Se -self.birth.

print("Age:", age)

def fee_balance(self):

balance=Student.TOTAL=FEE_self.fee_paid

Print ("Fee Balance:", balance)

def display_student (self ):

Parint("Student ID:", self.sid)

Print("Student Name:", self.name)

Print ("Marks:", self.m1, self.m2,self.m3)

Print ("Fee Paid: ", self. Fee_Paid)

self.calculate_average()

self.Calculate_CGPA()

self. fee_balance()

Print("_______ ")

Class college:

def __init__(self, code, name, location):

Self.code=code

self.name=name

Self.location=location

self. Student=[ ]

//def display_details(self):

def register_Student (self, student):

Self.Students. append (Student)

def display_details (self):

Print("college code:", self.code)

print("College Name:", self. name)

Print("location:", self.location)

Print ("\n Student Academic Report")

Print("==========")

for s in self. Students:

s. display_Student()

college = College ("Anil", "ANITS college", "sangivalasa")

s1 = Student(04, "Hasini", 85, 90, 78, 2007, 50000)

s2 = Student (42, "Bhavana", 88, 92,30, 2007, 49000)

s3= Student (07, "Hima", 70, 75,68, 2007, 20000)

College. register_Student (s1)

college. register_Student (s2)

college. register_Student (s3)

college.display_details ()
