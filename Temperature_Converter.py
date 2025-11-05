from colorama import Fore,Back,Style,init
init(autoreset=True)
print("_____________________________________________________________")
print(Fore.RED + Back.YELLOW + Style.BRIGHT + "|Welcome! To Temperature Converter|".center(61))
print("_____________________________________________________________")
restart = 1
while restart==1:
 
 try:
  fahrenheit = float(input(Fore.CYAN + Back.BLACK + "Enter temperature in Fahrenheit: "))
 except ValueError:
    print("Your input is invalid! Try again:")
    continue

 celsius = 5/9*(fahrenheit-32)
 print(Fore.GREEN + Back.BLACK + "Fahrenheit".ljust(25) + "Celsius")
 print(Fore.WHITE + Back.BLACK + f"{fahrenheit}".ljust(25) + f"{celsius}")

 print(Fore.MAGENTA + Back.BLACK + "     ---- List Choice ----")
 choice = input(Fore.YELLOW + Back.BLACK + "Do you want to print a list of temperature? (Yes/No): ").lower()

 if(choice=="yes"):
     fahrenheit_list = []
     celsius_list = []
     print(Fore.MAGENTA + Back.BLACK + "     ----- List Count -----")
     try:
        count = int(input(Fore.CYAN + Back.BLACK + "How many temperature you want to print: "))
        if(count<0):
           print(Fore.RED + Back.BLACK + "Your input is invalid! Try positive number: ")
           continue
     except ValueError:
        print(Fore.RED + Back.BLACK + "Your input is invalid")
        continue
     
     print(Fore.MAGENTA + Back.BLACK + "------- Enter Temperatures -------")
     for i in range(1,count+1):
         try:
          temp = float(input(Fore.BLUE + Back.BLACK + f"Enter {i} Temperature: "))
         except ValueError:
            print(Fore.RED + Back.BLACK + "Your input is invalid! Try again: ")
            continue
         
         fahrenheit_list.append(temp)
         celsius = 5/9*(temp-32)
         celsius_list.append(celsius)

     print(Fore.MAGENTA + Back.BLACK + "------- Temperature List -------")
     print(Fore.GREEN + Back.BLACK + "Fahrenheit".ljust(25) + "Celsius")
     for f,c in zip(fahrenheit_list,celsius_list):
       print(Fore.WHITE + Back.BLACK + f"{f:.1f}".ljust(25) + f"{c:.2f}")

     print(Fore.MAGENTA + Back.BLACK + "     ----- List Ended -----")
     restart_01 = input(Fore.BLUE + Back.BLACK + "Do you want to restart? (Yes/No): ").lower()
     if(restart_01=="yes"):
        restart = 1
     else:
        restart=0
        print(Fore.RED + Back.BLACK + "  -----Program has Ended!-----")
        print("_____________________________________________________________")
        print(Fore.RED + Back.YELLOW + Style.BRIGHT + "|Thanks! For using my Program|".center(61))
        print("_____________________________________________________________")
 else:
        restart = 0
        print(Fore.RED + Back.BLACK + "  -----Program has Ended!-----")
        print("_____________________________________________________________")
        print(Fore.RED + Back.YELLOW + Style.BRIGHT + "|Thanks! For using my Program|".center(61))
        print("_____________________________________________________________")