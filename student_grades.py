import pandas as pd

students = pd.DataFrame({
    "Name": ["Ahmed", "Sara", "Ali", "Mona", "Khaled"],
    "Grade": [85, 92, 78, 95, 88]
})

print(students)

print("Average:", students["Grade"].mean())

print("Highest Grade:", students["Grade"].max())

high_students = students[students["Grade"] >= 90]

print(high_students)
