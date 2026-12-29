print("=" * 100)
print("Welcome to Ride Builder")
print("=" * 100)
print("")
type = ""
choice = int(input("Enter 1 for TWO-WHEELER and 2 for CAR:  "))
if(choice == 1):
    print("You choose a Two-Wheeler")
    bike = int(input("enter 1 for Scooty and 2 for Mountain bike:   "))
    if(bike == 1):
        print("You choose a SCOOTY...")
        print("BEST FOR:-  FAMILY RIDES")
        type = "Scooty"
    elif(bike == 2):
        print("You choose a MOUNTAIN BIKE...")
        print("BEST FOR:-  OFF-ROAD ADVENTURE")
        type = "Mountain Bike"
    else:
        print("enter a proper option")
elif(choice == 2):
      print("You choose a Two-Wheeler")
      car = int(input("enter 1 for Sedan and 2 for SUV:    "))
      if(car == 1):
        print("You choose a SEDAN...")
        print("BEST FOR:-  FAMILY RIDES")
        type = "Sedan"
      elif(car == 2):
        print("You choose an SUV...")
        print("BEST FOR:-  OFF-ROAD ADVENTURE")
        type = "SUV(Sports Utillity Vehicle)"
      else:
        print("enter a proper option")
else:
    print("enter a proper option")

print("=====================YOUR RIDE=====================")
print("You will ride a ", choice)
print(f"The {choice} will be a/an ",type)
print("===================================================")