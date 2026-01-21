class Employee:
    company = "Google"
    
    def getSalary(self, signature):
        print(f"Salary for this employee working in {self.company} is {self.salary}\n{signature}")

    @staticmethod
    def greet():
        print("Good Morning, Sir")

    @staticmethod
    def time():
        print("The time is 9AM in the morning")

ajeet = Employee()
ajeet.salary = 100000
ajeet.getSalary("Thanks!") # Employee.getSalary(ajeet)
ajeet.greet() # Employee.greet()
ajeet.time()