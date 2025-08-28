class Smartphone:
    def __init__(self,name,company, operatingSystem):
        self.name = name
        self.company = company
        self.operatingSystem = operatingSystem

    def display_info(self):
        print(f"Name: {self.name}, company: {self.company}, operatingSystem: {self.operatingSystem}")

class gamingPhone(Smartphone):
    def __init__(self, name, company, operatingSystem, coolingSystem):
        super().__init__(name, company, operatingSystem)
        self.coolingSystem = coolingSystem
    
    def display_info(self):
        print(f"Gaming Phone: {self.name}, company: {self.company}, operatingSystem: {self.operatingSystem}, Cooling: {self.coolingSystem} ")

phone1 = Smartphone("Redmi", "Xiaomi", "MIUI")
phone2 = Smartphone("iphone", "Apple Inc", "iOS")
gaming_phone = gamingPhone("ROG Phone", "Asus", "Android", "Liquid Cooling")

phone1.display_info()
phone2.display_info()
gaming_phone.display_info()


