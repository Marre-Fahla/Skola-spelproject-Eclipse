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


#Klasser för fiender och dess subtyper
class Enemy:

    def __init__(self, name, hp, dmg):
        self.name = name
        self.hp = hp
        self.dmg = dmg

    def is_alive(self):
        return self.hp > 0

class Placeholder_Enemy1:
    def __init__(Enemy):
        super.__init__(name="Placeholder_Enemy1, hp=5, dmg=1")

class Placeholder_Enemy2:
    def __init__(Enemy):
        super.__init__(name="Placeholder_Enemy2, hp=10, dmg=3")

class Placeholder_Enemy3:
    def __init__(Enemy):
        super.__init__(name="Placeholder_Enemy3, hp=20, dmg=5")


#Klasser för föremål
class Item:
    def __init__(self, name, description, value):
        self.name = name
        self.description = description
        self.value = value

class Placeholder_Item1:
    def __init__(self, amt):
        self.amt = amt
        super().__init__(name="Placeholder_Item1",
                          description="".format(str(self.amt)),
                          value=self.amt)
          