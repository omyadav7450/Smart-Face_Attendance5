import os
import pandas as pd

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(BASE_DIR, "data")
STUDENT_DIR = os.path.join(DATA_DIR, "students")
TEACHER_DIR = os.path.join(DATA_DIR, "teachers")
CELEB_DIR = os.path.join(DATA_DIR, "celebrities")

def create_folder(path):
    if not os.path.exists(path):
        os.makedirs(path)

def input_student():
    faculty = input("Faculty (Science/Management/etc.): ").strip()
    class_name = input("Class (11/12): ").strip()
    section = input("Section (A/B/C): ").strip().upper()
    student_id = input("Student ID: ").strip()
    name = input("Name: ").strip()
    contact = input("Contact (optional): ").strip()
    email = input("Email (optional): ").strip()
    
    folder_path = os.path.join(STUDENT_DIR, faculty, f"{class_name}{section}")
    create_folder(folder_path)
    csv_path = os.path.join(folder_path, "students.csv")
    
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
    else:
        df = pd.DataFrame(columns=["ID","Name","Faculty","Class","Section","Contact","Email"])
    
    df.loc[len(df)] = [student_id,name,faculty,class_name,section,contact,email]
    df.to_csv(csv_path,index=False)
    print(f"Student {name} added successfully!")

def input_teacher():
    teacher_id = input("Teacher ID: ").strip()
    name = input("Name: ").strip()
    contact = input("Contact (optional): ").strip()
    email = input("Email (optional): ").strip()
    
    folder_path = os.path.join(TEACHER_DIR, name.replace(" ","_"))
    create_folder(folder_path)
    csv_path = os.path.join(folder_path, "teachers.csv")
    
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
    else:
        df = pd.DataFrame(columns=["ID","Name","Contact","Email"])
    
    df.loc[len(df)] = [teacher_id,name,contact,email]
    df.to_csv(csv_path,index=False)
    print(f"Teacher {name} added successfully!")

def input_celeb():
    celeb_name = input("Celebrity Name: ").strip()
    folder_path = os.path.join(CELEB_DIR, celeb_name.replace(" ","_"))
    create_folder(folder_path)
    print(f"Celebrity folder created at {folder_path}")

def main():
    while True:
        print("\n--- Smart Attendance Data Entry ---")
        print("1. Add Student")
        print("2. Add Teacher")
        print("3. Add Celebrity (data only)")
        print("4. Exit")
        choice = input("Enter choice: ").strip()
        if choice=="1": input_student()
        elif choice=="2": input_teacher()
        elif choice=="3": input_celeb()
        elif choice=="4": break
        else: print("Invalid choice!")

if __name__=="__main__":
    main()
