class Superhero:
    def __init__(self, name, power, health):
        self.name = name  # Encapsulated attribute: hero's name
        self.power = power  # Encapsulated attribute: hero's primary power
        self.health = health  # Encapsulated attribute: hero's health points

    def attack(self):
        print(f"{self.name} attacks using {self.power}!")

    def take_damage(self, damage):
        self.health -= damage
        if self.health < 0:
            self.health = 0
        print(f"{self.name} takes {damage} damage. Current health: {self.health}")

    def is_alive(self):
        return self.health > 0

class FlyingSuperhero(Superhero):
    def __init__(self, name, power, health, fly_speed):
        super().__init__(name, power, health)
        self.fly_speed = fly_speed  # Additional attribute for the subclass

    def fly(self):
        print(f"{self.name} soars through the sky at {self.fly_speed} mph!")

    # Overriding the attack method to demonstrate polymorphism
    def attack(self):
        print(f"{self.name} dives from the sky and attacks with {self.power}!")

# Example usage to bring it to life
hero1 = Superhero("Captain Strength", "super strength", 100)
hero1.attack()
hero1.take_damage(20)

hero2 = FlyingSuperhero("Sky Falcon", "laser eyes", 120, 300)
hero2.fly()
hero2.attack()
hero2.take_damage(30)
print(f"Is {hero2.name} still alive? {hero2.is_alive()}")