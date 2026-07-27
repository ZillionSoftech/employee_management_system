class Employee:
    def __init__(self, emp_id, name, salary):
        # Public Variable
        self.emp_id = emp_id

        # Protected Variable
        self._name = name

        # Private Variable
        self.__salary = salary

    def display(self):
        print("Employee ID :", self.emp_id)
        print("Employee Name :", self._name)
        print("Employee Salary :", self.__salary)


class Manager(Employee):
    def show_details(self):
        print("\nInside Child Class")

        # Public variable -> Accessible
        print("Employee ID :", self.emp_id)

        # Protected variable -> Accessible
        print("Employee Name :", self._name)

        # Private variable -> Not Accessible
        # print(self.__salary)     # Error

        # Correct way (Name Mangling)
        print("Employee Salary :", self._Employee__salary)


# Object Creation
emp = Manager(101, "Kamal", 50000)

print("Accessing from Outside Class")

# Public -> Accessible
print("Employee ID :", emp.emp_id)

# Protected -> Accessible (possible, but not recommended)
print("Employee Name :", emp._name)

# Private -> Not Accessible
# print(emp.__salary)       # Error

# Access using name mangling
print("Employee Salary :", emp._Employee__salary)

print("\nUsing Parent Method")
emp.display()

emp.show_details()