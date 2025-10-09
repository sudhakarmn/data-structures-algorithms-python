class Employee:
    def set_number_of_working_hours(self):
        self.number_of_working_hours = 40
    
    def display_working_hours(self):
        print(self.number_of_working_hours)

class Trainee(Employee):
    def set_number_of_working_hours(self): # method overriding
        self.number_of_working_hours = 45
    def reset_working_hours(self):
        super().set_number_of_working_hours() # super funtion used to access base class which parent class
    
employee = Employee()
employee.set_number_of_working_hours()
print("Emplayee Number of working hours are",end=' ')
employee.display_working_hours()
trainee = Trainee()
trainee.set_number_of_working_hours()
print("Tranee Number of working hours are",end=' ')
trainee.display_working_hours()
trainee.reset_working_hours()
print("after reset Number of working hours are",end=' ')
trainee.display_working_hours()


#-----------------------------------------------------------------------------

class Vehicle:
    def start(self):
        print("Starting vehicle...")

class Car(Vehicle):
    def start(self):
        print("Starting car...")

v = Vehicle()
c = Car()

v.start()  # Starting vehicle...
c.start()  # Starting car...
