# Grade Tracker - Level 1 Project

luckyname = input("Enter student name: ")
marks = int(input("Enter marks (out of 100): "))
if marks >= 90:
      grade = "A"
elif marks >= 75:
      grade = "B"
elif marks >= 50:
      grade = "C"
else:
      grade = "Fail"

print(f"{luckyname}'s grade is: {grade}")