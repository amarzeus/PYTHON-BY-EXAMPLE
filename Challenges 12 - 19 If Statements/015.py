#"  Q. Ask the user to enter their favourite colour.
#       If they enter "red", "RED" or "Red"
#       display the message "I like red too".
#       Otherwise, display the message
#       "I don't like [colour], I prefer red"."

color = input("Enter your favourite color: ")
if color == "Red" or color == "RED" or color == "red":
    print ("I like red too")
else:
    print ("I don't like", color, "I prefer red." )
