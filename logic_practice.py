#Joshua Egan 10-14-2025
age =int(input("Enter your age: "))
if age >= 18:
    print("Elligible for Voting")
else:
    print("Not Elligible for Voting")

temperature = int(input("Enter the temperature in Fahrenheit: "))
if temperature > 32:
    print("It's above freezing")
else:   
    print("It's freezing or below")  
   
car_speed = int(input("Enter the speed of the car: "))  
if car_speed > 65:
    print("You are speeding")
else:
    print("You are within the speed limit") 

score1 = float(input("Enter score 1: "))
score2 = float(input("Enter score 2: "))    
print("f{score1}=={score2}:", score1 == score2)
print("f{score1}!={score2}:", score1 != score2)
print("f{score1}>{score2}:", score1 > score2)
print("f{score1}<{score2}:", score1 < score2)
print("f{score1}>={score2}:", score1 >= score2)
print("f{score1}<={score2}:", score1 <= score2)

test_score = float(input("Enter your test score: "))
attendance = float(input("Enter your attendance percentage: "))
if test_score >= 70 and attendance >= 80:
    print("You pass the course")
else:
    print("You do not pass the course")

investment_amount = float(input("Enter the investment amount: "))
interest_rate = float(input("Enter the interest rate (as a percentage): ")) 
if investment_amount >= 1000 and interest_rate >= 5:
    print("You qualify for the special investment offer")   
else:
    print("You do not qualify for the special investment offer")

has_student_id = input("Do you have a student ID? (yes/no): ").lower()
has_library_card = input("Do you have a library card? (yes/no): ").lower()
if has_student_id == "yes" or has_library_card == "yes":
    print("You may enter the library.")
else:
    print("Access denied. You need a student ID or library card.") 

is_student = input("Are you a student? (yes/no): ").lower()
is_senior_citizen = input("Are you a senior citizen? (yes/no): ").lower()
if is_student == "yes" or is_senior_citizen == "yes":
    print("You are eligible for a discount.")
else:
    print("You are not eligible for a discount.")   

is_banned = input("Are you banned from the system? (yes/no): ").lower()
if not is_banned == "yes":
    print("You may access the system.")
else:
    print("Access denied due to ban.")


door_locked = input("Is the door locked? (yes/no): ").lower()
if not door_locked == "yes":
    print("You can enter the room.")    
else:
    print("The door is locked. You cannot enter.")

is_raining = input("Is it raining? (yes/no): ").lower()
has_umbrella = input("Do you have an umbrella? (yes/no): ").lower()
if is_raining == "yes" and not has_umbrella == "yes":
    print("You will get wet.")          
else:
    print("You will stay dry.")

    delivered = input("Has the package been delivered? (yes/no): ").lower()
if not delivered == "yes":
    print("The package is still in transit.")       
else:
    print("The package has been delivered.")

age = int(input("Enter your age: "))
years_worked = int(input("Enter the number of years worked: "))
employed_full_time = input("Are you employed full-time? (yes/no): ").lower()
eligible_for_social_security = (age >= 68 and years_worked >= 10) or employed_full_time == "yes"
if eligible_for_social_security:
    print("You are eligible for social security benefits.")
else:
    print("You are not eligible for social security benefits.") 
# Removed invalid git command
