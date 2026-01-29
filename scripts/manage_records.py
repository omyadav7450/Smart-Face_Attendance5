import os
import pandas as pd

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
STUDENT_DIR = os.path.join(BASE_DIR, "data","students")
TEACHER_DIR = os.path.join(BASE_DIR, "data","teachers")

def list_csv_files(folder):
    files=[]
    for root, dirs, f in os.walk(folder):
        for file in f:
            if file.endswith(".csv"): files.append(os.path.join(root,file))
    return files

def edit_csv(csv_path):
    df=pd.read_csv(csv_path)
    print(df)
    row=int(input("Enter row number to edit: "))
    for col in df.columns:
        val=input(f"{col} [{df.at[row,col]}]: ")
        if val.strip()!="": df.at[row,col]=val
    df.to_csv(csv_path,index=False)
    print("Updated successfully!")

def remove_csv_row(csv_path):
    df=pd.read_csv(csv_path)
    print(df)
    row=int(input("Enter row number to remove: "))
    df.drop(row,inplace=True)
    df.to_csv(csv_path,index=False)
    print("Removed successfully!")

def main():
    while True:
        print("\n--- Manage Records ---")
        print("1. Edit Student/Teacher")
        print("2. Remove Student/Teacher")
        print("3. Exit")
        choice=input("Choice: ").strip()
        if choice in ["1","2"]:
            csv_files = list_csv_files(STUDENT_DIR)+list_csv_files(TEACHER_DIR)
            for i,f in enumerate(csv_files): print(f"{i}. {f}")
            sel=int(input("Select CSV file by number: "))
            if choice=="1": edit_csv(csv_files[sel])
            else: remove_csv_row(csv_files[sel])
        elif choice=="3": break
        else: print("Invalid choice!")

if __name__=="__main__":
    main()
