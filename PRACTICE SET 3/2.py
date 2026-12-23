#Write a program to accept marks of 6 students and display them in a sorted manner.

students_marks=[]

stu1=int(input("enter your marks: "))
students_marks.append(stu1)

stu2=int(input("enter your marks: "))
students_marks.append(stu2)

stu3=int(input("enter your marks: "))
students_marks.append(stu3)

stu4=int(input("enter your marks: "))
students_marks.append(stu4)

stu5=int(input("enter your marks: "))
students_marks.append(stu5)

stu6=int(input("enter your marks: "))
students_marks.append(stu6)

students_marks.sort()
print(students_marks)
