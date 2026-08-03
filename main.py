print("=== Library Visit Planner ===")

day = input("Enter what day of the week it is: ").strip().capitalize()
weather = input("Enter the weather (sunny, rainy, snowy): ").strip().lower()
due = input("Do you have any books due? (yes/no): ").strip().lower()

print(f"---Your Library Planner For {day}---")

if day in ["Saturday", "Sunday"]:
    if weather == "sunny" and due == "yes":
            print("It's the weekend and sunny! Before You Start Playing Outside, Make Sure To Return Your Books To The Library And Have Fun.")
    elif weather == "sunny" and due == "no":
            print("It's the weekend and sunny! Enjoy your day outside and play safely.")
    elif [weather == "rainy" or weather == "snowy"] and due == "yes":
            print("It's the weekend but with bad weather! Make sure to return your books to the library before it starts getting worse and remember to take a coat, or umbrella with you.")
    elif [weather == "rainy" or weather == "snowy"] and due == "no":
            print("It's the weekend but with bad weather! Stay safe and enjoy your day inside.")
elif day in ["Monday", "Tuesday", "Wednesday", "Thursday"]:
    if weather == "sunny" and due == "yes":
            print("It's a weekday and sunny! Make sure to return your books to the library after school and do your homework before you go outside to play.")
    elif weather == "sunny" and due == "no":
            print("It's a weekday and sunny! Enjoy your day outside after school.")
    elif [weather == "rainy" or weather == "snowy"] and due == "yes":
            print("It's a weekday with bad weather! Make sure to return your books to the library after school before it starts getting worse and remember to take a coat, or umbrella with you.")
    elif [weather == "rainy" or weather == "snowy"] and due == "no":
            print("It's a weekday with bad weather! Stay safe and enjoy your day inside.")
elif day == "Friday":
    if weather == "sunny" and due == "yes":
            print("It's Friday and sunny! Make sure to return your all your due books in time to the library after school and have fun outside.")
    elif weather == "sunny" and due == "no":
            print("It's Friday and sunny! Enjoy your day outside after school.")
    elif [weather == "rainy" or weather == "snowy"] and due == "yes":
            print("It's Friday with bad weather! Make sure to return your books in time or you might be in trouble if  the library after school before it starts getting worse and remember to take a coat, or umbrella with you.")
    elif [weather == "rainy" or weather == "snowy"] and due == "no":
            print("It's Friday with bad weather! Stay safe and enjoy your day inside.")
else:
    print("Invalid day entered. Please enter a valid day of the week.")

print("=== End of Library Visit Planner ===")