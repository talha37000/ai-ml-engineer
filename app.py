import math
print("hello world")
print("2" * 10)
print("helo world")
Z = 2
print(math.ceil(2.2))
x = input("x:")
y = int(x)+1
print(f"x: {x} , y: {y}")
temprature = 15
if temprature > 30:
    print("drink water")
    print("stay home")
elif temprature > 20:
    print(" its nice")
else:
    print("its cold")
print("done")

high_income = True
high_credits = False
student = False
if (high_income or high_credits) and not student:
    print("eligible")
else:
    print("not eligible")
for number in range(1, 40, 4):
    print("attempt", number, (number)*3)

command = ""
while command != "quit":
    command = input(">")
    print("ECHO", command)
