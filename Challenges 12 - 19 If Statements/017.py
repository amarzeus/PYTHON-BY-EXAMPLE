#"  Q. Ask the user's age.
#       If they are 18 or over, display the message "You can vote".
#       If they are aged 17, display the message
#       "You can learn to drive". If they are 16,
#       display the message "You can buy a lottery ticket".
#       If they are under 16, display the message
#       "You can go Trick - or - Treating"."

name = str(input("What is your name? "))
age = int(input("What is your age? "))
if age >= 18:
    print (name, "You can vote")
elif age == 17:
    print (name, "You can learn to drive")
elif age == 16:
    print(name, "You can buy a lottery ticket")
else:
    print (name, "You can go Trick - or - Treating")
