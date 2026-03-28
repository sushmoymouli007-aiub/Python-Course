
m1 = int(input("Enter marks of Subject 1: "))
m2 = int(input("Enter marks of Subject 2: "))
m3 = int(input("Enter marks of Subject 3: "))
m4 = int(input("Enter marks of Subject 4: "))
m5 = int(input("Enter marks of Subject 5: "))


total = m1 + m2 + m3 + m4 + m5
average = total / 5

print("Total Marks:", total)
print("Average:", average)
      
if average >= 80:
    grade = "A+"
elif average >= 70:
    grade = "A"
elif average >= 60:
    grade = "A-"
elif average >= 50:
    grade = "B"
elif average >= 40:
    grade = "C"
else:
    grade = "F"

print("Grade:", grade)