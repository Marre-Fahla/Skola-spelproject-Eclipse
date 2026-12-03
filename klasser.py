#Klassen för spelaren.
class Player:
    def __init__(self, name, hp, dmg):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.dmg = dmg

    def is_alive(self): #Funktion som avgör om du lever.
        return self.hp > 0

    def take_hit(self, damage): #Funktion som gör att spelaren kan ta skada.
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0
        print(f"Du tog {damage} i skada! Din HP: {self.hp}/{self.max_hp}")

    def attack(self, target): #Funktion som låter dig skada andra.
        print(f"Du attackerar {target.name}!")
        target.take_hit(self.dmg)

    def grab_weapon(self, extra): #Funktion som gör att du kan ta upp vapen med annan skada.
        self.dmg += extra
        print(f"Din skada ökade med {extra} till {self.dmg}!")

    def grab_armour(self, extra): #Funktion som ändrar maxlivet när man tar upp rustning.
        self.max_hp += extra
        print(f"Din maxhälsa ökade med {extra} till {self.max_hp}!")

    def eat_food(self, amt): #Funktion som läker hälsa om man äter.
        self.hp += amt
        if self.hp > self.max_hp:
            self.hp = self.max_hp
        print(f"Du känner dig hälsosammare! Din HP: {self.hp}/{self.max_hp}")

    def show_status(self):
        print(f"Current HP: {self.hp}\nMax HP: {self.max_hp}\nDamage: {self.dmg}")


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

class Armour(Item):
    def __init__(self, name, description, value, defe):
        super().__init__(name, description, value)
        self.defe = defe

class Weapon(Item):
    def __init__(self, name, description, value, dmg):
        super().__init__(name, description, value)
        self.dmg = dmg

class Food(Item):
    def __init__(self, name, description, value, heal):
        super().__init__(name, description, value)
        self.heal = heal
          