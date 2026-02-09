# Import datetime module to work with dates
from datetime import datetime

# Define the Employee class to represent an employee with their details
class Employee:
    
    def __init__(self, name, hire_date, salary=0):
        """
        Constructor method to initialize an Employee object.
        
        Args:
            name (str): The name of the employee
            hire_date: The hire date parameter (note: currently not used, see below)
            salary (float, optional): The salary of the employee. 
                                     Must be positive. Defaults to 0 if invalid.
        """
        # Store the employee's name
        self.name = name
        
        # Validate the salary and store it if positive, otherwise set to 0
        if salary > 0:
          self.salary = salary
        else:
          self.salary = 0
          print("Invalid salary!")
          
        # Set the hire_date attribute to today's date (overrides the hire_date parameter)
        # Note: The hire_date parameter is not actually used; instead, today's date is set
        self.hire_date = datetime.today()
        
   # ...Other methods omitted for brevity ...
      
# Create an instance of the Employee class with invalid salary (negative value)
emp = Employee("Korel Rossi", -1000)

# Display the employee's information
print(emp.name)     # Prints the employee's name
print(emp.salary)   # Prints the employee's salary (will be 0 due to validation)
print(emp.hire_date) # Prints the hire date (today's date)