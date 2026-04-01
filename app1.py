file = "students.txt"

def create():
    try:
        open(file, "r").close()
    except:
        open(file, "w").close()

def ask_number(msg):
    x = input(msg)
    if x.isdigit():
        return x
    else:
        print("❌ Only numbers")
        return ask_number(msg)

def ask_text(msg):
    x = input(msg)
    if x != "":
        return x
    else:
        print("❌ Required")
        return ask_text(msg)

def add():
    print("\nADD")

    id = ask_number("ID: ")
    name = ask_text("Name: ")
    age = ask_number("Age: ")

    f = open(file, "a")
    f.write(id + "," + name + "," + age + "\n")
    f.close()

    print("Saved")
    menu()

def view():
    print("\nLIST")

    f = open(file, "r")
    lines = f.readlines()
    f.close()

    if len(lines) == 0:
        print("No data")
        menu()
        return

    for line in lines:
        data = line.strip().split(",")
        print("ID:", data[0], "| Name:", data[1], "| Age:", data[2])

    menu()

def search():
    print("\nSEARCH")

    text = input("ID or Name: ")

    f = open(file, "r")
    lines = f.readlines()
    f.close()

    found = False

    for line in lines:
        data = line.strip().split(",")

        if text == data[0] or text.lower() in data[1].lower():
            print("ID:", data[0], "| Name:", data[1], "| Age:", data[2])
            found = True

    if not found:
        print("Not found")

    menu()

def delete():
    print("\nDELETE")
    print("1. By ID")
    print("2. By Name")

    op = input("Choose: ")

    f = open(file, "r")
    lines = f.readlines()
    f.close()

    if op == "1":
        text = input("Enter ID: ")
    elif op == "2":
        text = input("Enter Name: ")
    else:
        print("Error")
        menu()
        return

    new_lines = []
    found = False

    for line in lines:
        data = line.strip().split(",")

        if (op == "1" and text == data[0]) or (op == "2" and text.lower() in data[1].lower()):
            found = True
        else:
            new_lines.append(line)

    if found:
        f = open(file, "w")
        f.writelines(new_lines)
        f.close()
        print("Deleted")
    else:
        print("Not found")

    menu()

def menu():
    create()

    print("\n1.Add 2.View 3.Search 4.Delete 5.Exit")
    op = input("Choose: ")

    if op == "1":
        add()
    elif op == "2":
        view()
    elif op == "3":
        search()
    elif op == "4":
        delete()
    elif op == "5":
        print("Bye 👋")
    else:
        print("Error")
        menu()

menu()