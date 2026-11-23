#Klassen för spelaren
class Player:
    def __init__(self, name, hp, dmg):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.dmg = dmg

    def is_alive(self):
        return self.hp > 0

    def take_hit(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0
        print(f"Du tog {damage} i skada! Din HP: {self.hp}/{self.max_hp}")

    def attack(self, target):
        print(f"Du attackerar {target.name}!")
        target.take_hit(self.dmg)

    def grab_weapon(self, extra):
        self.dmg += extra
        print(f"Din skada ökade med {extra} till {self.dmg}!")

    def grab_armour(self, extra):
        self.max_hp += extra
        print(f"Din maxhälsa ökade med {extra} till {self.max_hp}!")

    def eat_food (self, amt):
        self.hp += amt
        if self.hp > self.max_hp:
            self.hp = self.max_hp
        print(f"Du känner dig hälsosammare! Din HP: {self.hp}/{self.max_hp}")


#Klasser för fiender
class Enemy:

    def __init__(self, name, hp, dmg):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.dmg = dmg

    def is_alive(self):
        return self.hp > 0

    def take_hit(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0
        print(f"{self.name} tog {damage} i skada! {self.name}s HP: {self.hp}/{self.max_hp}")

    def attack(self, target):
            print(f"{self.name} attackerar dig!")
            target.take_hit(self.dmg)

#Klasser för föremål
class Item:
    def __init__(self, name, description, value):
        self.name = name
        self.description = description
        self.value = value

          