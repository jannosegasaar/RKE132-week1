#kirjutada programm, mis kysib kasutajalt nime ja tervitab teda nimepidi

#Algus
#Kysi kasutajalt eesnime
#Salvesta v22rtus muutujasse first_name
#V2ljastab tervitust> "Hello, <eesnimi>!"
#L6pp


first_name = input("Enter your first name:")
last_name = input("Enter your last name: ")
#print("Hello, " + first_name + "!")

print(f"Hello, {first_name} {last_name}!")