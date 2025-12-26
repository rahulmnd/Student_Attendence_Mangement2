import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


data = {
    "Student": ["Sujal","Ravi","Anita","Khushi","Vikram",
                "Riya","Arjun","Neha","Katrina","Kajol"],
    "Days_Present": [220,230,225,226,221,215,211,230,220,225],
    "Days_Absent": [10,0,5,4,9,15,19,0,10,5],
    "Total_Days": [230]*10
}


df = pd.DataFrame(data)


df["Attendance_Rate"] = (df["Days_Present"] / df["Total_Days"]) * 100


df = df.sort_values(by="Attendance_Rate", ascending=False)

print(df)

colors = plt.cm.viridis(df["Attendance_Rate"] / df["Attendance_Rate"].max())

plt.figure(figsize=(12,6))
bars = plt.bar(df["Student"], df["Attendance_Rate"], color=colors)


avg_attendance = df["Attendance_Rate"].mean()
plt.axhline(avg_attendance, color='red', linestyle='--',
            label=f'Average Attendance = {avg_attendance:.2f}%')


plt.xlabel("Students")
plt.ylabel("Attendance Rate (%)")
plt.title("Student Attendance Management System")
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.legend()


for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2,
             bar.get_height() + 0.3,
             f"{bar.get_height():.1f}%",
             ha='center', fontsize=9)

plt.tight_layout()
plt.show()
