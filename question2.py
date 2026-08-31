import pandas as pd
data={
    "Student_Name": ["Amit", "Riya", "Sourav", "Neha", "Rahul", "Rohan", "Mohan", "Gourav"],
    "Roll_Number": [101, 102, 103, 104, 105, 106, 107, 108 ],
    "Marks": [50, 60, 85, 85, 40, 55, 70, 45],
    "Attendance": [60, 88, 75, 92, 76, 95, 81, 50]
    
}

df = pd.DataFrame(data)

result=df[df["Marks"]>80]

print("--- Student Scoring Marks Above 80 ---")
print(result)