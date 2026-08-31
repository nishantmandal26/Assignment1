import pandas as pd
data={
    "Student_Name": ["Amit", "Riya", "Sourav", "Neha", "Rahul", "Rohan", "Mohan", "Gourav"],
    "Roll_Number": [101, 102, 103, 104, 105, 106, 107, 108 ],
    "Marks": [50, 60, 85, 85, 40, 55, 70, 45],
    "Attendance": [60, 88, 75, 92, 76, 95, 81, 50]
    
}

df = pd.DataFrame(data)

def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    elif marks >= 40:
        return "F"    
df["Grade"]=df["Marks"].apply(calculate_grade)     
print(df)   