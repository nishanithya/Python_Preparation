# import pickle

# students = [
#     {"name": "Nisha", "branch": "CSE", "year": 3},
#     {"name": "Rahul", "branch": "IT", "year": 2}
# ]
# with open("students.pkl", "wb") as f:
#     pickle.dump(students, f)

# print("Students data saved successfully!")
# with open("students.pkl", "rb") as f:
#     data = pickle.load(f)

# print("\nReading data from file:")
# for s in data:
#     print(f"Name: {s['name']} | Branch: {s['branch']} | Year: {s['year']}")
import pickle

students = []

for i in range(2):
    print(f"Enter details of student {i+1}:")
    name = input("Name: ")
    dept = input("Department: ")
    year = int(input("Year: "))

    students.append({"name": name, "dept": dept, "year": year})
# Serialize / Store
with open("students.pkl", "wb") as f:
    pickle.dump(students, f)
# Deserialize / Read back
with open("students.pkl", "rb") as f:
    data = pickle.load(f)
for s in data:
    print(s)


import pickle


students = []


for i in range(2):
    name = input("Enter name: ")
    branch = input("Enter branch: ")
    year = int(input("Enter year: "))


    student = {
        "name":
    {
        "name": name,
        "branch": branch,
        "year": year
    }
    }
    students.append(student)


with open("students.dat", "wb") as file:
    pickle.dump(students, file)


print("\nStudent details stored successfully")


with open("students.dat", "rb") as file:
    students = pickle.load(file)


print("\nStudent details read from file:")
for s in students:
   print(s)




   import pickle

students = []

for i in range(2):
    key = input("\nEnter student ID or Name (key): ")
    name = input("Enter name: ")
    branch = input("Enter branch: ")
    year = int(input("Enter year: "))

    student = {
        key: {
            "name": name,
            "branch": branch,
            "year": year
        }
    }

    students.append(student)

with open("students.dat", "wb") as file:
    pickle.dump(students, file)

print("\nStudent details stored successfully!")


with open("students.dat", "rb") as file:
    students = pickle.load(file)

print("\nStudent details read from file:\n")
for s in students:
    print(s)
