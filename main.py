# 3. Uy hayvonlari ovqatlanishi
class Pet:
    def __init__(self, name, daily_food):
        self.name = name
        self.daily_food = daily_food   

    def feeding_plan(self):
        return self.daily_food

    def __str__(self):
        return f"{self.name:12} | {self.daily_food:5} g/kun"



class Dog(Pet):
    def feeding_plan(self):
        return self.daily_food

    def __str__(self):
        return f"🐶 {self.name:10} → {self.daily_food} g/kun"


class Cat(Pet):
    def feeding_plan(self):
        return self.daily_food

    def __str__(self):
        return f"🐱 {self.name:10} → {self.daily_food} g/kun"


def show_feeding_plan(pets):
    print("\n" + "═" * 45)
    print("  KUNLIK OVQAT REJASI  ".center(45))
    print("═" * 45)
    print("Hayvon          Ovqat miqdori")
    print("─" * 45)

    total = 0
    for pet in pets:
        print(pet)
        total += pet.feeding_plan()

    print("─" * 45)
    print(f"Jami kunlik ovqat:          {total:5} gramm")
    print("═" * 45 + "\n")


pets = [
    Dog("Rex", 480),
    Dog("Layla", 620),
    Cat("Miya", 180),
    Cat("Simba", 210),
    Cat("Barsik", 195),
]

show_feeding_plan(pets)

print("\nSizning misol qiymatlaringiz:\n")
pets_example = [
    Dog("It", 500),
    Cat("Mushuk", 200),
]

show_feeding_plan(pets_example)
