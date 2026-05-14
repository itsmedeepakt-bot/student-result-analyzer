# Student Result Analyzer

n = int(input("Enter number of subjects: "))
marks = []

for i in range(n):
    m = int(input(f"Enter mark {i+1}: "))
    marks.append(m)

total = sum(marks)
average = total / n

# Grade calculation
if average >= 90:
    grade = 'A'
elif average >= 75:
    grade = 'B'
elif average >= 50:
    grade = 'C'
else:
    grade = 'F'

# Pass/Fail
if all(m >= 40 for m in marks):
    result = "Pass"
else:
    result = "Fail"

print("\n--- Result ---")
print("Total:", total)
print("Average:", average)
print("Grade:", grade)
print("Result:", result)