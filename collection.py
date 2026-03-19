students = [
    ("Kavi", 85, "Chennai"),
    ("Arun", 90, "Bangalore"),
    ("Meena", 78, "Chennai"),
    ("Ravi", 92, "Hyderabad"),
    ("Priya", 88, "Bangalore")
]


cities=set()
stud_details={}

for i in range(len(students)):
    cities.add(students[i][2])
    stud_details[students[i][0]]=students[i][1]

print("The unique cities are",cities)

print("Mark of students are",stud_details)


