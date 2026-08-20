

class Car:
    def __init__(self, model, year, color, for_sale):
         self.model = model
         self.year = year
         self.color = color
         self.for_sale = for_sale

    def drive(self):
         print(f"you drive the {self.model}")

    def stop(self):
        print(f"you stop the {self.model}")

    def honk(self):
         print(f"{self.model} goes: beep beep !!!")

    def info(self):
         print(f"{self.model}-{self.year}-{self.color}")
        
car1 = Car("Mustang", 2024, "Black", False)
car2 = Car("BMW M2", 1992, "Red", False)
car3 = Car("Toyota Supra", 1998, "White", False)
car4 = Car("Honda Civic", 2018, "Blue", True)
car5 = Car("Porsche 911", 2005, "Silver", False)
car6 = Car("Audi R8", 2017, "Grey", True)
car7 = Car("Nissan Skyline", 1999, "Black", False)
car8 = Car("Ford Mustang GT", 2022, "Yellow", True)
car9 = Car("Mercedes C-Class", 2015, "White", True)
car10 = Car("Chevrolet Camaro", 1970, "Orange", False)

print("Model:", car1.model)
print("Year:", car1.year)
print("Color:", car1.color)
print("For Sale:", car1.for_sale)

car1.drive()
car1.stop()
car3.honk()
car5.info()