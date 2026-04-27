# --- Simple "Interface" (Pythonic way without abc) ---
class CanSpeak:
    """
    Represents the ability to speak.
    A class inheriting from this should implement the 'speak' method.
    (Simpler version of the <<interface>> CanSpeak in UML)
    """
    def speak(self):
        """
        Placeholder method - subclasses should provide their own speaking behavior.
        """
        # This indicates that any class inheriting from CanSpeak is expected to override this method.
        raise NotImplementedError("Subclass must implement abstract method")

# --- Base Class ---
class Simpson(CanSpeak):
    """
    Base class for Simpson characters.
    Corresponds to the Simpson class in the UML diagram.
    Inherits from CanSpeak (like 'realizing' the interface).
    """
    def __init__(self, name, age, secret):
        """Initializes a Simpson character with basic attributes."""
        # Attributes: Data that describes an object
        # +String name (Public convention - no special prefix)
        self.name = name
        # +int age (Public convention)
        self.age = age
        # -String __secret (Private convention - using single underscore _ )
        # In Python, a single underscore is a convention meaning "internal use only".
        self._secret = secret # Changed from __secret for simplicity

        # Method: Speak is inherited from CanSpeak, will be overridden.
        # Method: get_secret is defined here.

    # Implementation of the 'speak' method from CanSpeak
    def speak(self):
        """Generic speak method - intended to be overridden."""
        # Calling super().speak() would raise NotImplementedError if not overridden by subclasses.
        # We'll let subclasses just provide their own directly.
        print(f"Hello from {self.name} (base Simpson)!")


    # Public method to access the "private" attribute
    # +get_secret() (Public method)
    def get_secret(self):
        """Returns the character's secret (accessing a 'private' attribute)."""
        return self._secret # Accessing the _secret attribute

    def __str__(self):
        """Provides a user-friendly string representation of the object."""
        return f"{self.name} (Age: {self.age})"

# --- Subclasses (Inheritance) ---
# Represents the "is-a" relationship (e.g., Homer is a Simpson)
# Depicted by Simpson <|-- Homer in the UML
class Homer(Simpson):
    """
    Represents Homer Simpson, inheriting from Simpson.
    Corresponds to the Homer class in the UML diagram.
    """
    def __init__(self, name, age, secret):
        """Initializes Homer Simpson."""
        # Inheritance: Call the parent class (Simpson) constructor
        super().__init__(name, age, secret)
        # Association: Homer drinks 0..* DuffBeer
        # This is implemented by holding a list of DuffBeer objects.
        self.drunk_beers = []
        # Association: Homer drives 0 or 1 HomersCar
        # This is implemented by holding a reference to a HomersCar object, or None.
        self.car = None # None indicates 0 (Optional)

    # Overriding the speak method with Homer's unique sound
    # +speak() (Public method, overrides parent)
    def speak(self):
        """Homer's unique speak sound."""
        return "D'oh!"

    # +eat_donuts() (Public method)
    def eat_donuts(self):
        """Homer eats donuts."""
        return "Mmm... donuts"

    # +go_to_work() (Public method)
    # Dependency: This method depends on (uses) a NuclearPlant object.
    # Abstraction: This public method hides the complex internal steps of going to work.
    def go_to_work(self, plant): # Depends on 'plant' object
        """Initiates Homer's work routine, demonstrating abstraction and dependency."""
        print(f"\n{self.name} is starting the work routine for {plant.name}.")
        # Calling internal/private methods that are part of the abstraction
        self._get_dressed() # Calling a 'private' internal method
        self._drive(self.car) # Calling an internal method that depends on self.car
        self._enter_building(plant) # Calling an internal method that depends on 'plant'
        self._clock_in() # Calling a 'private' internal method
        return f"{self.name} routine complete."

    # Private/Internal methods (using _ convention) - part of the abstraction
    # Depicted with '-' visibility in UML
    def _get_dressed(self):
        """Internal step: Homer gets dressed."""
        print(f"  > {self.name} is getting dressed.")

    # Method demonstrating Dependency on HomersCar
    def _drive(self, car): # Depends on 'car' object
        """Internal step: Homer drives the car."""
        if car:
            print(f"  > {self.name} is driving the {car.color} {car.model}.")
        else:
            print(f"  > {self.name} has no car to drive!")

    def _enter_building(self, building): # Depends on 'building' object
        """Internal step: Homer enters a building."""
        print(f"  > {self.name} is entering the building ({building}).")

    def _clock_in(self):
        """Internal step: Homer clocks in."""
        print(f"  > {self.name} is clocking in.")

    # Association Implementation: drinks 0..* DuffBeer
    # Implemented by adding to the drunk_beers list.
    def drink(self, beer): # Uses 'beer' object
        """Homer drinks a Duff Beer."""
        self.drunk_beers.append(beer)
        print(f"{self.name} drinks a {beer.brand}.")

    # Dependency Implementation: pays for items (depends on item and plant for income context)
    # This method shows Homer using income (implicitly linked to the plant) to pay for items
    # demonstrating the dependency chain Item -> Homer -> Plant
    # Depicted by Skateboard/Saxophone ..> Homer and Homer ..> NuclearPlant
    def pay_for_item(self, item, plant): # Depends on 'item' and 'plant' objects
         """Homer uses earnings (from plant) to pay for an item."""
         print(f"{self.name} uses earnings (from {plant.name}) to pay for the {type(item).__name__}.")


class Marge(Simpson):
    """
    Represents Marge Simpson, inheriting from Simpson.
    Corresponds to the Marge class in the UML diagram.
    """
    # Overriding speak method with Marge's unique sound
    def speak(self):
        """Marge's unique speak sound."""
        return "Hmmmm~"

class Bart(Simpson):
    """
    Represents Bart Simpson, inheriting from Simpson.
    Corresponds to the Bart class in the UML diagram.
    """
    def __init__(self, name, age, secret):
        """Initializes Bart Simpson."""
        super().__init__(name, age, secret)
        # Aggregation: Bart owns 0 or 1 Skateboard
        # Implemented by holding a reference to a Skateboard object, or None.
        self.skateboard = None # None indicates 0 (Optional)

    # Overriding speak method with Bart's unique sound
    # +speak() (Public method, overrides parent)
    def speak(self):
        """Bart's unique speak sound."""
        return "Eat my shorts!"

    # Aggregation Implementation: owns 0..1 Skateboard
    def set_skateboard(self, skateboard): # Takes Skateboard or None
        """Sets or removes Bart's skateboard."""
        self.skateboard = skateboard
        # Check if skateboard is not None before accessing its attribute
        if skateboard:
            print(f"{self.name} now owns a {skateboard.model} skateboard.")
        else:
            print(f"{self.name} no longer owns a skateboard.")


class Lisa(Simpson):
    """
    Represents Lisa Simpson, inheriting from Simpson.
    Corresponds to the Lisa class in the UML diagram.
    """
     # Overriding speak method with Lisa's unique sound
    def speak(self):
        """Lisa's unique speak sound."""
        return "If anyone wants me, I'll be in my room."

    # Dependency Implementation: plays Saxophone
    # +play() (Public method)
    def play(self, instrument): # Depends on 'instrument' object
        """Lisa plays an instrument."""
        print(f"{self.name} plays the {instrument.type} saxophone.")

class Maggie(Simpson):
    """
    Represents Maggie Simpson, inheriting from Simpson.
    Corresponds to the Maggie class in the UML diagram.
    """
     # Overriding speak method with Maggie's unique sound
    def speak(self):
        """Maggie's unique speak sound."""
        return "*pacifier sound*" # Assuming a sound is a form of speaking for Maggie

# --- Other Classes (involved in relationships) ---

# Association Class (Target of Homer's drinks association)
class DuffBeer:
    """
    Represents a Duff Beer.
    Corresponds to the DuffBeer class in the UML diagram.
    """
    def __init__(self, brand):
        """Initializes a Duff Beer."""
        # Attribute: brand (Public)
        self.brand = brand

    def __str__(self):
        """String representation of Duff Beer."""
        return self.brand

# Aggregation Class (Part in Bart's owns aggregation)
class Skateboard:
    """
    Represents a Skateboard.
    Corresponds to the Skateboard class in the UML diagram.
    Part in Bart's aggregation.
    """
    def __init__(self, model):
        """Initializes a Skateboard."""
        # Attribute: model (Public)
        self.model = model

    def __str__(self):
        """String representation of Skateboard."""
        return self.model

# Aggregation Class (Whole in Family aggregation)
# Aggregates 1..* Simpson members.
class Family:
    """
    Represents a Family unit.
    Corresponds to the Family class in the UML diagram.
    Aggregates 1..* Simpson members (the parts).
    """
    def __init__(self, lastName):
        """Initializes a Family."""
        # Attribute: lastName (Public)
        self.lastName = lastName
        # Aggregation: has 1..* Simpson - represented by a list of Simpson objects.
        self.members = [] # Start with an empty list

    # Aggregation Implementation: adds members
    def add_member(self, member): # Takes a Simpson object
        """Adds a member to the family."""
        # Multiplicity 1..* means a Family should have at least 1 member.
        # This code allows adding members, but doesn't strictly enforce the minimum
        # or maximum (no upper limit specified in 1..*). Strict enforcement
        # would add more complexity.
        self.members.append(member)
        print(f"{member.name} is now a member of the {self.lastName} family.")

    def __str__(self):
        """String representation of the Family."""
        return f"The {self.lastName} Family"


# Dependency Class (Homer depends on this for income context)
# Depicted by Homer ..> NuclearPlant in UML
class NuclearPlant:
    """
    Represents the Nuclear Plant.
    Corresponds to the NuclearPlant class in the UML diagram.
    Homer depends on this (uses it for work).
    """
    def __init__(self, name):
        """Initializes the Nuclear Plant."""
        # Attribute: name (Public)
        self.name = name

    def __str__(self):
        """String representation of the Nuclear Plant."""
        return self.name

# Dependency Class (Lisa depends on this to play)
# Depicted by Lisa ..> Saxophone in UML
class Saxophone:
    """
    Represents a Saxophone.
    Corresponds to the Saxophone class in the UML diagram.
    Lisa depends on this (uses it to play).
    """
    def __init__(self, type):
        """Initializes a Saxophone."""
        # Attribute: type (Public)
        self.type = type

    def __str__(self):
        """String representation of Saxophone."""
        return f"{self.type} Saxophone"

# Composition Class (Whole)
# Depicted by HomersCar *-- Engine and HomersCar *-- Wheel
class HomersCar:
    """
    Represents Homer's Car.
    Corresponds to the HomersCar class in the UML diagram.
    Composed of Engine and Wheels (the parts).
    """
    def __init__(self, model, color):
        """Initializes Homer's Car."""
        # Attributes: model, color (Public)
        self.model = model
        self.color = color
        # Composition: Car creates/owns its parts (Engine and Wheels)
        # Multiplicity "1" for Engine - create exactly one Engine when the Car is made
        self.engine = Engine(type="V6")
        # Multiplicity "4" for Wheels - create exactly 4 Wheels when the Car is made
        self.wheels = [Wheel(size="15 inch") for _ in range(4)] # Create 4 Wheel objects in a list
        # Aggregation: carries 1..5 Simpson occupants - represented by a list of Simpson objects.
        self.occupants = [] # Start with an empty list
        # Association: driven by 0 or 1 Homer - represented by a reference to a Homer object, or None.
        self.driver = None # None indicates 0 (Optional)

    # Composition Implementation: Parts created in constructor (__init__)
    # This shows the parts are owned and created by the whole (the Car).
    # If the Car object is deleted, these part objects would typically also be garbage collected
    # if they aren't referenced elsewhere.

    # Association Implementation: drives (Car's perspective) - Multiplicity 0..1 Homer
    def set_driver(self, driver): # Takes a Homer object or None
         """Sets or removes the driver of the car."""
         # Could add logic to ensure only one driver if multiplicity is strictly enforced
         self.driver = driver
         if driver:
             print(f"The {self.color} {self.model} is now driven by {driver.name}.")
         else:
             print(f"The {self.color} {self.model} currently has no driver.")

    # Aggregation Implementation: carries 1..5 Simpson occupants
    def add_occupant(self, occupant): # Takes a Simpson object
        """Adds an occupant to the car."""
        # Enforce maximum multiplicity of 5
        if len(self.occupants) < 5:
             self.occupants.append(occupant)
             print(f"{occupant.name} got into the {self.color} {self.model}.")
        else:
             print(f"The {self.color} {self.model} is full! Cannot add {occupant.name}.")

    def remove_occupant(self, occupant): # Takes a Simpson object
        """Removes an occupant from the car."""
        if occupant in self.occupants:
            self.occupants.remove(occupant)
            print(f"{occupant.name} got out of the {self.color} {self.model}.")
            # Optional: Add logic to check if minimum multiplicity 1..5 is met after removal
            # depending on exact system requirements.
        else:
             print(f"{occupant.name} is not in the {self.color} {self.model}.")

    def __str__(self):
        """String representation of the Car, including composed parts."""
        engine_desc = str(self.engine)
        # Check if wheels list is not empty before accessing its elements
        wheels_desc = f"{len(self.wheels)}x {self.wheels[0].size} Wheels" if self.wheels else "No Wheels"
        occupants_desc = f", Occupants: {len(self.occupants)}" if self.occupants else ""
        return f"{self.color} {self.model} (with {engine_desc}, {wheels_desc}{occupants_desc})"


# Composition Class (Part in HomersCar composition)
class Engine:
    """
    Represents a Car Engine.
    Corresponds to the Engine class in the UML diagram.
    Part of HomersCar composition.
    """
    def __init__(self, type):
        """Initializes an Engine."""
        # Attribute: type (Public)
        self.type = type
        # No back-reference to Car usually in Composition part - highlights dependency on the whole

    def __str__(self):
        """String representation of Engine."""
        return f"{self.type} Engine"

# Composition Class (Part in HomersCar composition)
class Wheel:
    """
    Represents a Car Wheel.
    Corresponds to the Wheel class in the UML diagram.
    Part of HomersCar composition.
    """
    def __init__(self, size):
        """Initializes a Wheel."""
        # Attribute: size (Public)
        self.size = size
         # No back-reference to Car usually in Composition part - highlights dependency on the whole

    def __str__(self):
        """String representation of Wheel."""
        return f"{self.size} Wheel"


# --- Example Usage / Scripted Narrative ---
# This block demonstrates creating objects and calling methods based on the diagram.
# It acts as a simple script to show the modeled relationships and behaviors.
if __name__ == "__main__":
    print("--- The Simpsons: A Scripted Day in Springfield ---")
    print("Based on the UML Class Diagram")

    # --- 1. Object Creation ---
    print("\n--- Creating Objects (Instances of Classes) ---")
    # Create instances for the characters explicitly in the diagram
    homer = Homer(name="Homer", age=40, secret="Loves donuts")
    marge = Marge(name="Marge", age=38, secret="Tall blue hair")
    bart = Bart(name="Bart", age=10, secret="Prank master")
    lisa = Lisa(name="Lisa", age=8, secret="Jazz enthusiast")
    maggie = Maggie(name="Maggie", age=1, secret="Pacifier user")
    # Removed Grampa Abe as he's not explicitly a subclass in the diagram

    # Create instances of other classes
    plant = NuclearPlant(name="Springfield Nuclear Power Plant")
    # HomersCar Composition: creating the Car automatically creates its Engine and Wheels parts
    h_car = HomersCar(model="Sedan", color="Pink")
    duff = DuffBeer(brand="Duff")
    duff_lite = DuffBeer(brand="Duff Lite") # Another beer instance
    skate = Skateboard(model="Krusty Board")
    sax = Saxophone(type="Alto")
    simpsons_family = Family(lastName="Simpson")


    # --- 2. Establishing Key Relationships (Connecting Objects) ---
    print("\n--- Establishing Relationships (Connecting Objects) ---")

    # Family Aggregation: Adding members to the Family object
    simpsons_family.add_member(homer)
    simpsons_family.add_member(marge)
    simpsons_family.add_member(bart)
    simpsons_family.add_member(lisa)
    simpsons_family.add_member(maggie)
    # Note: Multiplicity 1..* for Family members implies the family should ideally not be empty.

    # Bart's Skateboard Aggregation: Setting the skateboard object for Bart
    bart.set_skateboard(skate)
    bart.set_skateboard(None) # Demonstrate setting to None (0..1 multiplicity)

    # Homer's Car Association: Linking Homer and the Car objects
    homer.car = h_car # Homer now references the car (Association: Homer 1 -- 1 HomersCar)
    h_car.set_driver(homer) # Car now references Homer as driver (Association: HomersCar 1 -- 1 Homer)


    # --- 3. Actions and Interactions (Calling Methods) ---
    print(f"\n--- Morning ---")

    # Characters Speak (Inheritance, Realization of CanSpeak interface)
    # Only include characters explicitly in the diagram as subclasses
    print(f"{homer.name}: {homer.speak()}")
    print(f"{lisa.name}: {lisa.speak()}")
    print(f"{bart.name}: {bart.speak()}")
    print(f"{marge.name}: {marge.speak()}")
    print(f"{maggie.name}: {maggie.speak()}")


    # Accessing attributes (Visibility) - Using the public method
    # Keep this as it demonstrates the public getter for a private attribute which is modeled.
    print(f"\nBart's secret (via public method): {bart.get_secret()}")

    # Homer goes to work (Dependency on Plant, Abstraction/internal methods)
    # This method call demonstrates several concepts
    print(f"\nTime for work!")
    print(homer.go_to_work(plant)) # Depends on 'plant' object


    # Lisa plays (Dependency on Saxophone)
    print(f"\nLisa feels musical.")
    lisa.play(sax) # Depends on 'sax' object


    # Homer pays for items (Dependency chain: Item -> Homer -> Plant)
    # This method call demonstrates dependencies on 'item' and 'plant'
    print(f"\nUh oh, bills are due!")
    homer.pay_for_item(skate, plant)
    homer.pay_for_item(sax, plant)


    print(f"\n--- Evening ---")

    # Family gets in the car (Carries Occupants Aggregation, Multiplicity 1..5)
    print(f"Family outing time!")
    # Add occupants to the car object
    h_car.add_occupant(homer)
    h_car.add_occupant(marge)
    h_car.add_occupant(bart)
    h_car.add_occupant(lisa)
    h_car.add_occupant(maggie)
    # Try adding an extra occupant to test the limit (Multiplicity constraint)
    # abraham = Simpson(name="Grampa Abe", age=80, secret="Sleeps a lot") # If you create this object
    # h_car.add_occupant(abraham) # ... this line would test the limit

    print(f"Current occupants in the car: {[o.name for o in h_car.occupants]}")
    print(f"Car status: {h_car}") # Shows composed parts (Engine, Wheels) and occupants


    # Homer drinks beer (Association, Multiplicity 0..*)
    print(f"\nTime to relax.")
    # Call the drink method multiple times to show 0..* multiplicity
    homer.drink(duff)
    homer.drink(duff_lite)
    homer.drink(duff) # Drink another
    print(f"{homer.name} has had {len(homer.drunk_beers)} beers.")
    print(f"Beers drunk: {[b.brand for b in homer.drunk_beers]}") # Show the brands


    print("\n--- End of Day ---")