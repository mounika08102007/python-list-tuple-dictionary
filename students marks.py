students=()
n=int(input("Enter number of students:"))
for i in range(n):
    id=int(input("Enter id:"))
    name=input("Enter name:")
    print("Enter 5 subjects mark:")
    m1=int(input("Enter mark 1:"))
    m2=int(input("Enter mark 2:"))
    m3=int(input("Enter mark 3:"))
    m4=int(input("Enter mark 4:"))
    m5=int(input("Enter mark 5:"))
    student=(id,name,m1,m2,m3,m4,m5)
    students=students+(student,)
print("\n All Student details:")
for s in students:
    print(s)
search_id=int(input("Enter student ID to search:"))
for s in students:
    if s[0]==search_id:
        print("Student found",s)
highest=students[0]
for s in students:
    total=s[2]+s[3]+s[4]+s[5]+s[6]
    htotal=highest[2]+highest[3]+highest[4]+highest[5]+highest[6]
    if total>htotal:
        highest=s
print("Students with highest marks:",highest)
print("Students scored less than 40 marks:")
if s[2]<40 or s[3]<40 or s[4]<40 or s[5]<40 or s[6]<40:
    print(s)
else:
    print("No student scored less than 40 marks")
for s in students:
    total=s[2]+s[3]+s[4]+s[5]+s[6]
    avg=total/5
    print("ID",s[0],"name",s[1],"Average:",avg)
