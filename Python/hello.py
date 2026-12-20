while True:
    print("Who's your mommy?")
    user_input = input("")
    if user_input.lower() in ("vi anh", "mommy", 'you'):
        print("Good boy~~")
    else:
        print("Bad boy!", "\nMommy will punish you!")
        break
