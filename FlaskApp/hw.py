
class Teacher:
    def __init__(self, name, subject, Salary):
        self.name = name
        self.subject = subject
        self.salary = Salary
    
    def get_details(self):
        return f"{self.name} teaches {self.subject} and gets {self.salary}."
    
    def education(self):
        return "Masters in Education"
    

class Department:
    def __init__(self, name):
        self.name = name
        self.teachers = [] 

    def add_teacher(self, teacher):
        self.teachers.append(teacher)
    
    def get_department_details(self):
        details = f"Department: {self.name}\n"
        details += "Teachers:\n"
        total = 0
        for teacher in self.teachers:
            details += f"- {teacher.get_details()}\n"
            total += teacher.salary
        details += f"Total Salary Expenditure: {total}\n"
        return details

# Creating teacher instances
teacher1 = Teacher("Alice Smith", "Mathematics", 50000)
teacher2 = Teacher("Bob Johnson", "Science", 60000)
teacher3 = Teacher("Charlie Brown", "Mathematics", 40000)
teacher4 = Teacher("Diana Prince", "Geography", 45000)

# Creating a department and adding teachers to it
math_science_department = Department("Math & Science")
math_science_department.add_teacher(teacher1)
math_science_department.add_teacher(teacher2)
math_science_department.add_teacher(teacher3)

history_geography_department = Department("History & Geography")
history_geography_department.add_teacher(teacher4)

# Displaying department details
print(math_science_department.get_department_details())
print(history_geography_department.get_department_details())
