import pandas as pd
import random
from datetime import datetime, timedelta

employee_names = [
    "Abdullah Zaman", "Qais Kambeer", "Zinia Hakim", "Haya Suleman",
    "Mehdi Kambeer", "Hashim Kardar", "Haneen Yousuf", "Saadi Yousuf",
    "Umar Jehangir", "Aleezay Sikandar", "Ufaq Arslan", "Zumer Yousuf",
    "Kashmala Mubeen", "Moyeed Mubeen", "Kaif Jamal", "Ziyad Sultan",
    "Kabeera Begum", "Safoora", "Mahir Fareed", "Malik Fareed",
    "Qasim Fareed", "Rabeel", "Birbal Fareed", "Van Fateh Ramzal",
    "Adam Bin Mohammad", "Talia Murad", "Jehan Sikander", "Haroon Shahid",
    "Mehmal Ibraheem", "Hamayun", "Farishty Ibrahim", "Areej Shah",
    "Meerab", "Carl", "Jannat", "Amraha", "Aliyan Margate",
    "Konjh Hakim", "Ayesha Gull", "Bahary Gull", "Maliha", "Wajdan",
    "Halal Fareed", "Mahbeena Mubeen", "Salar Sikander", "Junaid",
    "Faris Ghazi", "Faizi Hanim", "Celine", "Sabreena"
]

used_ids = set()
def generate_employee_id():
    while True:
        emp_id = random.randint(10000, 99999)  
        if emp_id not in used_ids:
            used_ids.add(emp_id)
            return emp_id
\
employees = []
for name in employee_names:
    emp_id = generate_employee_id()
    employees.append({
        "employee_id": emp_id,
        "employee_name": name
    })

start_date = datetime(2023, 1, 1)
end_date = datetime(2025, 12, 31)

data = []
current = start_date

while current <= end_date:
    for emp in employees:
        status = random.choices(
            ["Present", "Absent", "Leave", "Late"],
            weights=[75, 10, 10, 5]
        )[0]

        data.append({
            "employee_id": emp["employee_id"],
            "employee_name": emp["employee_name"],
            "date": current.strftime("%Y-%m-%d"),
            "status": status
        })
    current += timedelta(days=1)

df = pd.DataFrame(data)
df.to_csv("attendance.csv", index=False)

print(" Data Generated Successfully ")
