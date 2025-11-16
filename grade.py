# Student Grade Evaluation Program

# Accept marks for 5 subjects
marks = []
for i in range(1, 6):
    score = float(input(f"Enter marks of subject {i}: "))
    marks.append(score)

# Calculate average
average = sum(marks) / len(marks)

# Determine grade
if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "Fail"

# Output
print("Average Marks:", average)
print("Grade:", grade)
