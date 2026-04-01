file = "students.txt"

def create_file():
    try:
        f = open(file, "r")
        f.close()
    except:
        f = open(file, "w")
        f.close()

def save(id, name, age):
    f = open(file, "a")
    f.write(id + "," + name + "," + age + "\n")
    f.close()

def read():
    students = []

    f = open(file, "r")
    lines = f.readlines()
    f.close()

    for line in lines:
        data = line.strip().split(",")
        students.append(data)

    return students