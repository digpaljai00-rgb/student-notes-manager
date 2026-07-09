def add():
    note=input("Enter the note: ")
    with open("notes.txt","a") as f:
        f.write(note + "\n")
        print("note added sucessfully!")

def view():
    with open("notes.txt","r") as f:
        content=f.read()
        if content:
            print(content)
        else:
            print("no notes found")

def search():
    keyword=input("enter the note to serach: ")
    
    with open("notes.txt", "r") as f:
        content=f.read()
        
        if keyword in content:
            print("note found!")
        else:
            print("note not found!")


while True:
    print("\n1. Add Note")
    print("2. View Note")
    print("3. Search Note")
    print("4. Exit Note")
     
    choice=input("enter your choice: ")

    if choice=="1":
        add()
    elif choice=="2":
        view()
    elif choice=="3":
        search()
    elif choice=="4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")