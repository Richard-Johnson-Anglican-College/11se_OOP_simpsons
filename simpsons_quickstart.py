class Character:
    def __init__(self, name, age, catchphrase):
        self.name = name
        self.age = age
        self.catchphrase = catchphrase
        self.energy = 100
    
    def speak(self):
        print(f"{self.name}: {self.catchphrase}")
    
    def eat_donut(self):
        self.energy += 20
        print(f"{self.name} ate a donut! Energy: {self.energy}")
    
    def introduce(self):
        print(f"Hi, I'm {self.name}, I'm {self.age} years old.")


def main():
    print("=" * 40)
    print("SPRINGFIELD - OOP BASICS")
    print("=" * 40)
    
    homer = Character("Homer", 39, "D'oh!")
    bart = Character("Bart", 10, "Eat my shorts!")
    lisa = Character("Lisa", 8, "I'm Lisa Simpson!")
    
    print("\n--- Meet the Simpsons ---")
    homer.introduce()
    bart.introduce()
    lisa.introduce()
    
    print("\n--- Catchphrases ---")
    homer.speak()
    bart.speak()
    lisa.speak()
    
    print("\n--- Donut Time! ---")
    homer.eat_donut()
    homer.eat_donut()
    bart.eat_donut()
    
    print("\n--- Final Energy Levels ---")
    print(f"{homer.name}: {homer.energy}")
    print(f"{bart.name}: {bart.energy}")
    print(f"{lisa.name}: {lisa.energy}")
    
    print("\n" + "=" * 40)
    print("KEY CONCEPTS:")
    print("1. Class = blueprint for objects")
    print("2. Object = instance of a class")
    print("3. __init__ = constructor")
    print("4. self = refers to the instance")
    print("5. Methods = functions in a class")
    print("=" * 40)


if __name__ == "__main__":
    main()
