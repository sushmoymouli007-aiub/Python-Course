marks = []
total = 0

for i in range(5):
    m = int(input("Enter mark: "))
    marks.append(m)
    total += m

average = total / 5

print("Total Marks:", total)
print("Average:", average)

if average >= 80:
    print("Grade: A+")
elif average >= 70:
    print("Grade: A")
elif average >= 60:
    print("Grade: A-")
elif average >= 50:
    print("Grade: B")
elif average >= 40:
    print("Grade: C")
else:
    print("Grade: F")