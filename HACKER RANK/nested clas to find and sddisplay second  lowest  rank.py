#user names and grades used in nested list
#second lowest grade

students=[]
n=int(input("Enter the number of students:"))
for i in range(n):
    name=input("Enter the name:")
    score=float(input("Enter the score:"))
    students.append([name,score])
students.sort(key=lambda x:x[1])
print(students)
second=sorted(set([x[1] for x in students]))[1]
print(second)
result=[x[0] for x in students if x[1]==second]
result.sort()
print(result)

