import csv
import os
from datetime import datetime
filename="Attendance.csv"
if not os.path.exists(filename):
    with open(filename,"w",newline="") as file:
        writer=csv.writer(file)
        writer.writerow(["Date","Student name","Status"])

def mark_attendance():
    date=datetime.now().strftime("%Y-%m-%d")
    while True:
        name=input("Enter student name(if done type exit): ")
        if name.lower()=='exit':
            break
        status=input("Type P=Present----A=Absent").upper()
        if status=='P':
            status="Present"
        elif status=="A":
            status='Absent'
        else:
            print("Invalid input!!:Type either P or A: ")
            continue
        with open(filename,"a",newline="") as file:
            writer=csv.writer(file)
            writer.writerow([date,name,status])
        print(f"Attendance recorded for {name}")
def view_attendance():
    if not os.path.exists(filename):
        print("Attendance record doesn't exists!!")
        return
    with open(filename,"r")as file:
        reader=csv.reader(file)
        for r in reader:
            print("{:<15} {:<20} {}".format(*r))
while True:
    print("====Attendance details====")
    print("1.Mark attendance")
    print("2.View attendance")
    print("3.Exit")
    ch=int(input("enter your choice: "))
    if ch==1:
        mark_attendance()
    elif ch==2:
        view_attendance()
    elif ch==3:
        print("Exiting,Thank you")
        break
    else:
        print("Invalid input check again!")