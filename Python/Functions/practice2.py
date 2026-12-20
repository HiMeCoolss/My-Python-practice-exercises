import random
def powerball():
    number1 = random.randrange(1,60)
    number2 = random.randrange(1,60)
    number3 = random.randrange(1,60)
    number4 = random.randrange(1,60)
    number5 = random.randrange(1,60)
    powerball_number = random.randrange(1,36)
    message = "Today's numbers are " + str(number1) + ", " + str(number2) + ", " + str(number3) + ", " + str(number4) + ", " + str(number5) + ", and the Powerball number is " + str(powerball_number)
    return message

print(powerball())
