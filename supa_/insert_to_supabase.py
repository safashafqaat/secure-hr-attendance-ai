import pandas as pd
from supa_connection import supabase

df = pd.read_csv("attendance.csv")  

employees_df = df[["employee_id", "employee_name"]].drop_duplicates()

try:
    response = supabase.table("employees").upsert(
        employees_df.to_dict(orient="records"),
        on_conflict="employee_id" 
    ).execute()
    print(" Employees inserted successfully")
except Exception as e:  
    print(" Employees insert error:", e)



chunk_size = 500  
for i in range(0, len(df), chunk_size):
    chunk = df.iloc[i:i+chunk_size]
    try:
        response = supabase.table("attendance").insert(
            chunk.to_dict(orient="records")
        ).execute()
    except Exception as e:
        print(f" Attendance insert error at chunk {i}: {e}")

print("Attendance data inserted successfully")
