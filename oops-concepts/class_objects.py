class Employee:
    def enter_employee_details(self):
        self.name="Sudhakar"
    
    def display_employee_details(self):
        print("Displaying Name",self.name)

employee = Employee()
employee.enter_employee_details() # this should be called to display name since name init here
employee.display_employee_details() # first method should be called to display



# to overcome the above issue, use __init__ default method

class employeetwo:
    def __init__(self):
        self.name="Sudhakar"
    
    def display_employee_details(self):
        print("__init__ : Displaying Name",self.name)

employee_two = employeetwo()
employee_two.display_employee_details() 
