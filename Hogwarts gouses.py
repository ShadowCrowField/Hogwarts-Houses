gryffindor = 0
slytherin = 0
hufflepuff = 0
ravenclaw = 0

print("Do you like dawn or dusk?")
print(" 1) Dawn")
print(" 2) Dusk")

Q1 = int(input(" 1) or 2) ?"))

if Q1 == 1:
    gryffindor += 1
    ravenclaw += 1
elif Q1 == 2:
    hufflepuff += 1
    slytherin += 1
else:
    print("Wrong input.")

print("When I´m dead, I want people to remember me as:")
print(" 1) The Good")
print(" 2) The Great")
print(" 3) The Wise")
print(" 4) The Bold")

Q2 = int(input(" 1); 2); 3) or 4) ?"))
if Q2 == 1:
    hufflepuff += 2
elif Q2 == 2:
    slytherin += 2
elif Q2 == 3:
    ravenclaw += 2
elif Q2 == 4:
    gryffindor += 2
else:
    print("Wrong input.")

print("Which kind of instument most pleases your ear?")
print(" 1) The violin")
print(" 2) The trumpet")
print(" 3) The piano")
print(" 4) The drum")

Q3 = int(input(" 1); 2); 3) or 4) ?"))
if Q3 == 1:
    slytherin += 4
elif Q3 == 2:
    hufflepuff += 4
elif Q3 == 3:
    ravenclaw += 4
elif Q3 == 4:
    gryffindor += 4
else:
    print("Wrong input.")

print("gryffindor")
print(gryffindor)
print("slytherin")
print(slytherin)
print("hufflepuff")
print(hufflepuff)
print("ravenclaw")
print(ravenclaw)