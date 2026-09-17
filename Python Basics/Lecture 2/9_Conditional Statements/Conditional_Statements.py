# Condition Statement
# if-elif-else (Syntax)
# Using the if
age=21
# age2=16
if(age >=18):
    print("This is person can vote and apply for license")
    print("can drive")

# Using the if and elif

light = "red"
if (light == "green"):
    print("You can go")
elif (light == "red"):
    print("you have to stop")
elif(light == "yellow"):
    print("you have to wait")

# Using the if, elif and else
light = ""
if (light == "green"):
    print("You can go")
elif (light == "red"):
    print("you have to stop")
elif(light == "yellow"):
    print("you have to wait")
else:
    print("Light is broken")

age2=16
if(age2 >=18):
    print("This is person can vote and apply for license and can drive")
else:
    print("can not drive")