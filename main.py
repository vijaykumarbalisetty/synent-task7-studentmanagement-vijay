import json

FILE = "students.json"

def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)
        
def add_student():
    data = load_data()

    student = {
        "id": input("Enter ID: "),
        "name": input("Enter Name: "),
        "age": input("Enter Age: "),
        "course": input("Enter Course: ")
    }

    data.append(student)
    save_data(data)

    print("Student added!")
    
def view_students():
    data = load_data()

    for s in data:
        print(s)
            
def update_student():
    data = load_data()
    sid = input("Enter ID: ")

    for s in data:
        if s["id"] == sid:
            s["name"] = input("New Name: ")
            s["age"] = input("New Age: ")
            s["course"] = input("New Course: ")
            save_data(data)
            print("Updated!")
            return

    print("Not found!")   
    
def delete_student():
    data = load_data()
    sid = input("Enter ID: ")

    data = [s for s in data if s["id"] != sid]
    save_data(data)

    print("Deleted!")     
    
def main():
    while True:
        print("\n1.Add 2.View 3.Update 4.Delete 5.Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            break
        else:
            print("Invalid")

main()            