# List to store student records
students = []

# Get number of student records
n = int(input("Enter No of records: "))

# Collect each student's details
for i in range(n):
    print(f"Enter Details of student-{i+1}")
    name = input("Enter Student name: ").strip()
    education = input("Enter Higher Education: ").strip()
    skill = input("Enter Primary Skill: ").strip()
    grad_year = input("Enter Year of Graduation: ").strip()
    
    students.append((name, education, skill, grad_year))

# Get job role requirements
print("\nEnter Job Role Requirement")
req_skill = input("Enter Skill: ").strip()
req_education = input("Enter Higher Education: ").strip()
req_grad_year = input("Enter Year of Graduation: ").strip()

# Flag to check if any student matches
found = False

# Check for matching candidates
for student in students:
    if (student[1].lower() == req_education.lower() and
        student[2].lower() == req_skill.lower() and
        student[3] == req_grad_year):
        print(student)
        found = True

if not found:
    print("No such candidate")