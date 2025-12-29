class Person:
    def person_info(self):
        print("Person class information")

    def fun(self):
        print("Person Function")


class Company:
    def company_info(self):
        print("Company information")

    def fun(self):
        print("Company function")


class Employee(Person, Company):  # multiple inheritance
    def emp_info(self):
        print("Employee Info")

    def call_fun(self):
        super().fun()  # calls fun() from Person (first parent)


emp = Employee()
emp.person_info()
emp.company_info()
emp.emp_info()
emp.call_fun()
