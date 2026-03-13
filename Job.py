class Personal Info:

def  __init__(self,name, dob, contact, email):

Self.name=name 

Self.dob = dob

self. contact: contact

self.email:email.

def display_Personal(self):

Print("Name:", seIf.name)

Print ("Date of Birth:", self.dob)

Print("Contact.Number:", self.contact)

print("Email:", self.email)

Class Education (Personal Info):

def __init__(self, name, dob, contant, email, degree, University,Year, CGPA):

Personal Info __init__(self, name, dob, contact, email)

self. degree = degree

Self. university = university

self.Year = Year

self.CGPA=CGPA

def display_education (self):

Print ("Degree: ", self.degree)

Print ("University:", self. university)

Print(" Year of Graduation:", self. Year)

Print ("CGPA:", Self.CGPA)

Class Experience (Education):

def __init__(sel, name, dob, contact, email, degree, university Year, CGPA, company, role, Years_exp, skills):

Education __init__(self, name, dob, contact, email, degree, university, Year, CGPA)

self. company = company

self.Years_exp = Years_exp

self. role=role

self. skills = Skills

def display_experience(self):

Print("company Name:", self.company)

print(" Job Role:", sef.role)

Print(" Years of Experience: ",self. Years_exp)

Print("Skills:", self.skills)

class Candidate profile (self):

def display_profile (self):

print("\n___Candidate profile__")

Self.display_Personal()

print("\n__Education Details__")

self. display_Education()

Prind("\n___Work experience__")

Self.display_experience()

def check_eligibility (self):

if self. Years_exp>5:

print("Eligible for Senior Role")

else

print(" Eligible for Junior Role")

C1 = Candidate profile ("Hasini", "01-02-2004", "7032606887", "hasini@gmail.com","B.tech," "ANITS" 2020,8.0," Infosys","Software Engineer ", 6, "Python, Java")

C2 = Candidate profile ("Jyoshna", "27-08-2006", "7569243937", "Jyoshna@gmail.com","B.tech", "ANITS", 2012, 9.0, "Tcs", "Electrical Engineer", 3 , "Python", C")

c1.display_profile()

c1.Check_eligibility()

c2.display_Profile()

c2.Check_eligibility()
