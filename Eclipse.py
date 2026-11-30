import title, klasser

hero = klasser.Player("Struggler", 100, 8)
fiend1 = klasser.Enemy("Yokai", 100, 15)
fiend2 = klasser.Enemy("Ghoul", 50, 10)
fiend3 = klasser.Enemy("Hound", 30, 5)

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
            print(hero.show_status)
        else:
            print("Ogiltigt svar, försök igen.")

