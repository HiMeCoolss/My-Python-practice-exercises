import SimpleGUICS2Pygame.simpleguics2pygame as sg
import math
import random as rd

high = 100
low = 0
secret_number = 0
remaining_guesses = 0

def new_game():
    global remaining_guesses, secret_number
    secret_number = rd.randrange(low, high)
    remaining_guesses = math.ceil(math.log((high - low + 1), 2)) 
    print('New game. range is from ' + str(low) + ' to ' + str(high)) 
    print('Number of remaining guesses is ' + str(remaining_guesses))
    print('')

def range_100():
    global high
    high = 100
    new_game()
    
def range_1000():
    global high
    high = 1000
    new_game()

def input_guess(guess):
    global remaining_guesses
    guess_number = int(guess)
    remaining_guesses -= 1
    print('Guess was', guess)
    print('Number of remaining guesses is ' + str(remaining_guesses))
    if guess_number == secret_number:
        print('Correct!')
        print('')
        new_game()
    elif remaining_guesses > 0:
        if guess_number < secret_number:
            print('Higher!')
            print('')
        elif guess_number > secret_number:
            print('Lower!')
            print('')
    else:
        print('You ran out of guesses. The number was ' + str(secret_number))
        print('')
        new_game()

f = sg.create_frame("Guess the number", 800, 800)
f.set_canvas_background('black')
f.add_button('Range is [0, 100)', range_100, 150)
f.add_button('Range is [0, 1000)', range_1000, 150)
f.add_input('Enter your guess:', input_guess, 150)

new_game()

f.start()