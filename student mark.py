students={}
n=int(input("Enter no of students"))
for i in range(n):
    name=input("Enter student name")
    marks=int(input("Enter mark"))
    students[name]=marks
search=input("Enter student name:")
if search in students:
    print("Marks:",students[search])
else:
    print("Student not found")