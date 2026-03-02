from student import marks
students_list = []
marks1 = {"Maths": 85, "Physics": 78, "Chemistry": 90}
student1 = marks(1, "Krishna", marks1)
marks2 = {"Maths": 75, "Physics": 88, "Chemistry": 80}
student2 = marks(2, "Rama", marks2)
students_list.append(student1)
students_list.append(student2)
print("----- Student Details -----")
for s in students_list:
    sid, sname = s.get_student_details()
    print("ID:", sid, "Name:", sname, "Total Marks:", s.calculate_total())
print("\nTotal number of students:", len(students_list))
print("\nStudent Names:")
for s in students_list:
    sid, sname = s.get_student_details()
    print(sname)
print("\nID, Name and Total Marks:")
for s in students_list:
    sid, sname = s.get_student_details()
    print("ID:", sid, "Name:", sname, "Total:", s.calculate_total())
print("\nSubjects of First Student:")
for subject in students_list[0]._marks:
    print(subject)
print("\nMarks of First Student:")
for subject in students_list[0]._marks:
    print(students_list[0]._marks[subject])
print("\nAverage Marks:")
for s in students_list:
    total = s.calculate_total()
    count = len(s._marks)
    average = total / count
    sid, sname = s.get_student_details()
    print("Name:", sname, "Average:", average)
highest = students_list[0]
for s in students_list:
    if s.calculate_total() > highest.calculate_total():
        highest = s

sid, sname = highest.get_student_details()
print("\nHighest Total Marks Student:", sname, "-", highest.calculate_total())
print("\nStudent Names in Reverse Order:")
for i in range(len(students_list)-1, -1, -1):
    sid, sname = students_list[i].get_student_details()
    print(sname)











