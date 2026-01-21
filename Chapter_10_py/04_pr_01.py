class Programmer:
    company = "Microsoft"

    def __init__(self, name, product):
        self.name = name
        self.product = product

    def getInfo(self):
        print(f"The name of the {self.company} programmer is {self.name} and the productis {self.product}")

ajeet = Programmer("Ajeet", "Skype")
ankita = Programmer("Ankita", "GitHub")
ajeet.getInfo()
ankita.getInfo()
