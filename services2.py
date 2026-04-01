from data import add, get_all

def is_number(text):
    return text.isdigit()

def add_menu():
    print("\n--- ADD STUDENT ---")

    id = input("ID: ")
    if not is_number(id):
        print("❌ Only numbers")
        return

    name = input("Name: ")

    age = input("Age: ")
    if not is_number(age):
        print("❌ Only numbers")
        return

    add(id, name, age)
    print("✅ Saved")

def view():
    print("\n--- LIST ---")

    students = get_all()

    if len(students) == 0:
        print("No students")
        return

    for s in students:
        print("ID:", s[0], "| Name:", s[1], "| Age:", s[2])

def search():
    print("\n--- SEARCH ---")

    text = input("Enter ID or Name: ")

    students = get_all()
    found = False

    for s in students:
        if text == s[0] or text.lower() in s[1].lower():
            print("ID:", s[0], "| Name:", s[1], "| Age:", s[2])
            found = True

    if not found:
        print("❌ Not found")