import title, klasser

hero = Player("Struggler, 3, 0.5")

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

while True:
    # välj på 1. gå in i rum, 2. se egenskaper, 3. se inventory
    svar = input("Vad vill du göra? (Dörr/Redskap/Status) ")
    
    if svar == "Dörr" or svar == "dörr":
        print("Du öppnade dörren och gick in")
        break  
    elif svar == "Redskap" or svar == "redskap": #OBS! ITEMs måste fixas först
        print("")
    elif svar == "Status" or svar == "status": #OBS! Spelare ska skapas
        print("")
        exit()
    else:
        print("Ogiltigt svar, försök igen.")

