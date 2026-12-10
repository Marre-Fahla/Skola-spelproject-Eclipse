#Klassen för spelaren.
class Player:
    def __init__(self, name, hp, dmg):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.dmg = dmg
        self.inv = []
        self.fill = 0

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

    def grab_item(self, item):
        self.inv.append(item)
        self.fill += 1
        if isinstance(item, Weapon):
            self.dmg += item.value
            print(f"Din skada ökade med {item.value} till {self.dmg}!")
        elif isinstance(item, Armour):
            self.max_hp += item.value
            print(f"Din maxhälsa ökade med {item.value} till {self.max_hp}!")
        elif isinstance(item, Food):
            print(f"Du plockade upp {item.name} som kan hela dig {item.value} HP!")



    # def grab_weapon(self, item): #Funktion som gör att du kan ta upp vapen med annan skada.
    #     self.inventory.append(item)
    #     self.fill += 1
    #     print(f"Din skada ökade med {item.value} till {self.dmg}!")

    # def grab_armour(self, item): #Funktion som ändrar maxlivet när man tar upp rustning.
    #     self.inventory.append(item)
    #     self.fill += 1
    #     print(f"Din maxhälsa ökade med {item.value} till {self.max_hp}!")

    def eat_food(self, amt): #Funktion som läker hälsa om man äter.
        self.hp += amt
        if self.hp > self.max_hp:
            self.hp = self.max_hp
        print(f"Du känner dig hälsosammare! Din HP: {self.hp}/{self.max_hp}")

    def show_inventory(self):
        if len(self.inv) != 0:
            for item in self.inv:
                print(f"\n{item.name}: {item.description}; {item.value} skada eller försvar\n")
        return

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

    def __str__(self):
        return ""

class Armour(Item):
    def __init__(self, name, description, value):
        super().__init__(name, description, value)

class Weapon(Item):
    def __init__(self, name, description, value):
        super().__init__(name, description, value)

class Food(Item):
    def __init__(self, name, description, value):
        super().__init__(name, description, value)
          