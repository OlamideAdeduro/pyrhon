# PART 1 - USER INPUT
city = input("Enter your city name:")
temp = float(input("Enter today's temperature in c: "))

#PART 2 - IF STATEMENT
if temp > 35:
    print("Warning: It is very hot today!")

    #PART 3 - IF-ELSE
    if temp > 25:
        print("Great day to go outside!")
    else: 
        print("Grab a jacket before you go out!")

        # PART 4 - IF-ELIF-ELSE
        if temp > 35:
            print("weather: scorching Hot")
        elif temp > 25:
            print("weather: warm and sunny")
        elif temp > 15:
            print("weather: cool and breezy")
        else:
            print("weather: cold - stay warm!")

            # PART 5 - DATETIME MODULE
            import datetime
            import calendar 

            now = datetime.datetime.now()
            print("city:", city)
            print("Time now:", now)

            print(calendar.calendar(now.year))