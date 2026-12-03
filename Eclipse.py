import title, klasser, random

#Karaktärer
hero = klasser.Player("Struggler", 100, 8)
fiend1 = klasser.Enemy("Yokai", 100, 15)
fiend2 = klasser.Enemy("Ghoul", 50, 10)
fiend3 = klasser.Enemy("Hound", 30, 5)

#Föremål
armour1 = klasser.Armour("placeholder","placeholder", 20)
armour2 = klasser.Armour("placeholder","placeholder", 30)
armour3 = klasser.Armour("placeholder","placeholder", 50)

weapon1 = klasser.Weapon("Dolk", "Den är ganska average i längd", 15)
weapon2 = klasser.Weapon("Lie", "Vem e du? de e jag som e döden", 20)
weapon3 = klasser.Weapon("Claymore", "Junpei let them crit Iori. Is that a P3R refrence", 30)

food1 = klasser.Food("Monster flesh","placeholder", 5)
food2 = klasser.Food("Old apple","placeholder", 10)
food3 = klasser.Food("Potion","placeholder", 30)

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


while hero.is_alive():
    while True:
        # välj på 1. gå in i rum, 2. se egenskaper, 3. se inventory
        svar = input("Vad vill du göra? (Dörr/Redskap/Status) ")

        # Under följande delval för dörr måste det hända något baserat på vilken dörr man väljer.
        if svar == "Dörr" or svar == "dörr":
            while True:
                door_choice = input("Välj en dörr (1/2/3): ")

                if door_choice == "1":
                    print("Du valde den första dörren.")
                    break
                elif door_choice == "2":
                    print("Du valde den andra dörren.")
                    break
                elif door_choice == "3":
                    print("Du valde den tredje dörren.")
                    break
                else:
                    print("Ogiltigt val.")
            break

        elif svar == "Redskap" or svar == "redskap": #OBS! ITEMs måste fixas först
            print("")
        elif svar == "Status" or svar == "status": 
            hero.show_status()
        else:
            print("Ogiltigt svar, försök igen.")

