import title, klasser, random, slut

#Karaktärer
hero = klasser.Player("Struggler", 100, 5,)
fiend1 = klasser.Enemy("Yokai", 80, 10, 15)
fiend2 = klasser.Enemy("Ghoul", 50, 8, 11)
fiend3 = klasser.Enemy("Hound", 30, 4, 8)

#Föremål
armour1 = klasser.Armour("läderbrynja", "Hjälper inte mycket men minskar sår på ytan.", 15)
armour2 = klasser.Armour("Ringbrynja", "Akta så att inte håret fastnar.", 30)
armour3 = klasser.Armour("Riddarrustning", "Äntligen har du en chans att överleva till kostnaden av svett.", 50)
armourX = klasser.Armour("Berserker Armor", "Dina brutala tankar kan nu bli verkliga.", 200)

weapon1 = klasser.Weapon("Dolk", "Den är ganska average i längd", 15)
weapon2 = klasser.Weapon("Lie", "Vem e du? de e jag som e döden", 20)
weapon3 = klasser.Weapon("Claymore", "Junpei let them crit Iori. Is that a P3R refrence?", 30)

food1 = klasser.Food("Monster flesh","Vidrigt, hur kan det ens läka en?", 5)
food2 = klasser.Food("Old apple","Mums fillibaba, lite mjukt bara.", 15)
food3 = klasser.Food("Potion","Smakar som momo-mofa saft.", 30)

#Inventory
inv = hero.show_inventory() 

print(f"Du vandrar genom en mörk skog under att kraftigt regn tills du kommer fram till en slottsruin som lyses \nupp av en solförmörkelse.\n ")

while True:
    svar = input("Vill du fortsätta och gå in i ruinen? (Y/N) ")
    
    if svar == "Y" or svar == "y":
        print("\nDu gick in i slottsruinen \nVälkommen till...")
        break  
    elif svar == "N" or svar == "n":
        print(f"Du återvände säkert och ingen skada har skett.\nSpelet är avslutat!")
        exit()
    else:
        print("Ogiltigt svar, försök igen.")

print(title.TITLE)

fiende = [fiend1, fiend2, fiend3]
while hero.is_alive() and len(fiende) > 0:
        # välj på 1. gå in i rum, 2. se egenskaper, 3. se inventory
        svar = input("Vad vill du göra? ([1]Dörr / [2]Redskap / [3]Status) ")

        # Under följande delval för dörr måste det hända något baserat på vilken dörr man väljer.
        if svar == "Dörr" or svar == "dörr" or svar =="1":
            while True:
                door_choice = input("Välj en dörr ( 1 / 2 / 3 ): ")
                if door_choice in ["1", "2", "3"]:
                    print(f"Du valde dörr {door_choice}.")
                    break
                   
                else:
                    print("Ogiltigt val.")

            door_outcome = random.randint(1, 3)
            if door_outcome == 1:
                print(f"Du öppnar dörren och rummet är tomt.\nDu går vidare till nästa rum.\n")

            elif door_outcome == 2:
                redskap = [armour1, armour2, armour3, armourX, weapon1, weapon2, weapon3, food1, food2, food3]
                vald_redskap = random.choice(redskap)
                print(f"Du öppnar dörren och hittar en skattkista med en {vald_redskap.name}!")
                hero.grab_item(vald_redskap)
            
            elif door_outcome == 3:
                
                vald_fiende = random.choice(fiende)
                print(f"Du öppnar dörren och möter en fiende! Det är en {vald_fiende.name}\n")
                
                while hero.is_alive() and vald_fiende.is_alive():
                    val = input("[S]. Slå / [2]. Använd redskap ").upper()
                    if val == "S":
                        hero.attack(vald_fiende)
                    elif val == "2":
                        if len(hero.inv) == 0:
                            print("Inventoryt är tomt!!\n")
                            continue

                        else:
                            for redskap in hero.inv:
                                print(f"-{redskap.name}")                          
                            val_name = input("Vad vill du använda?").lower()

                            for redskap in hero.inv:
                                if redskap.name.lower() == val_name:
                                    if isinstance(redskap, klasser.Weapon):
                                        hero.dmg += redskap.value
                                        print(f"Du väljer {redskap.name}!({redskap.description})")

                                    elif isinstance(redskap, klasser.Armour):
                                        hero.max_hp += redskap.value
                                        print(f"Du tar på dig{redskap.name}")

                                    elif isinstance(redskap, klasser.Food):
                                        hero.eat_food(redskap.value)
                                        hero.inv.remove(redskap)
                                    break
                   
                    if vald_fiende.is_alive():
                        vald_fiende.attack(hero)

                if hero.is_alive():
                    print("DU BESEGRADE MONSTRET!\n")
                    fiende.remove(vald_fiende)
                else:
                    print("du föll i strid...")
                    print()


        elif svar == "Redskap" or svar == "redskap" or svar == "2":
            hero.show_inventory()

        elif svar == "Status" or svar == "status" or svar == "3": 
            hero.show_status()
            
        else:
            print("Ogiltigt svar, försök igen.")

if hero.is_alive:
    print(f"GRATTISSS DU BESEGRADE SISTA FIENDE!!!🎉🥳\n Du lämnar slottsruinerna....")
    print(slut.SLUT)


   
    