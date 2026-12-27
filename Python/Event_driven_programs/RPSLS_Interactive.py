import random as rd
import SimpleGUICS2Pygame.simpleguics2pygame as sg

button_click = 'none'
count = 5
computer_message = 'none'
result_message = 'none'
player_message = 'none'
warning_display = False


def click_rock():
    global button_click
    if button_click == 'none' and count > 0:
        button_click = 'rock'
        rpsls()
        timer.stop()


def click_Spock():
    global button_click
    if button_click == 'none' and count > 0:
        button_click = 'Spock'
        rpsls()
        timer.stop()


def click_paper():
    global button_click
    if button_click == 'none' and count > 0:
        button_click = 'paper'
        rpsls()
        timer.stop()


def click_lizard():
    global button_click
    if button_click == 'none' and count > 0:
        button_click = 'lizard'
        rpsls()
        timer.stop()


def click_scissors():
    global button_click
    if button_click == 'none' and count > 0:
        button_click = 'scissors'
        rpsls()
        timer.stop()


def click_retry():
    """Handles the retry button. If clicked before the timer runs out or before
    a valid choice is made, it prints a warning on the frame's canvas."""
    global button_click, count
    global computer_message, player_message, result_message
    global warning_display

    if button_click == 'none' and count > 0:
        warning_display = True
        button_click = 'retry warning'
        timer.stop()
    else:
        warning_display = False
        button_click = 'none'
        count = 5
        computer_message = 'none'
        player_message = 'none'
        result_message = 'none'

        timer.start()


def name_to_number():
    """Converts the player's choice into a number."""
    global button_click
    if button_click == 'rock':
        return 0
    elif button_click == 'Spock':
        return 1
    elif button_click == 'paper':
        return 2
    elif button_click == 'lizard':
        return 3
    elif button_click == 'scissors':
        return 4
    else:
        return 'not valid'


def number_to_name(number):
    """Converts the computer's choice into a name."""
    if number == 0:
        return 'rock'
    elif number == 1:
        return 'Spock'
    elif number == 2:
        return 'paper'
    elif number == 3:
        return 'lizard'
    elif number == 4:
        return 'scissors'


def rpsls():
    """Calculates the result of a game and prints it on the frame's canvas."""
    global computer_message
    global result_message
    global player_message
    player_number = name_to_number()
    comp_number = rd.randrange(0, 5)
    comp_choice = number_to_name(comp_number)
    if (comp_number - player_number) % 5 == 1 or (comp_number - player_number) % 5 == 2:
        computer_message = 'Computer chooses:' + ' ' + comp_choice
        player_message = 'Player chooses:' + ' ' + button_click
        result_message = 'Computer wins!'
    elif (comp_number - player_number) % 5 == 0:
        computer_message = 'Computer chooses:' + ' ' + comp_choice
        player_message = 'Player chooses:' + ' ' + button_click
        result_message = "Player and computer tie!"
    else:
        computer_message = 'Computer chooses:' + ' ' + comp_choice
        player_message = 'Player chooses:' + ' ' + button_click
        result_message = "Player wins!"


def draw(canvas):
    """Displays text on to the frame's canvas."""
    if button_click != 'none' and button_click != 'retry warning':
        canvas.draw_text(computer_message, [100, 100], 40, 'white', 'sans-serif')
        canvas.draw_text(player_message, [100, 200], 40, 'white', 'sans-serif')
        canvas.draw_text(result_message, [100, 300], 40, 'white', 'sans-serif')
    elif warning_display and button_click == 'retry warning':
        canvas.draw_text(
            'You must pick something and play before retrying!',
            [60, 100],
            40,
            'white',
            'sans-serif',
        )
    elif button_click == 'none' and count == 0:
        canvas.draw_text('Too late! You lose.', [100, 100], 40, 'white', 'sans-serif')
    else:
        canvas.draw_text('Choose one!', [100, 100], 40, 'white', 'sans-serif')
        canvas.draw_text(
            'Rock, Paper, Scissors, Spock or Lizard?',
            [100, 200],
            40,
            'white',
            'sans-serif',
        )
        canvas.draw_text(str(count), [100, 300], 40, 'white', 'sans-serif')
    if result_message == 'Player wins!':
        canvas.draw_text(
            'You fucking cheeky nigger.', [100, 400], 40, 'white', 'sans-serif'
        )


def decrement():
    """Decreases the variable count by one."""
    global count
    if count > 0:
        count -= 1
    if count == 0:
        timer.stop()


def print_count():
    """prints the current value of the variable count."""
    decrement()
    print(count)


def end_program():
    """Ends program."""
    timer.stop()
    frame.stop()


frame = sg.create_frame('RPSLS', 1000, 800)
frame.set_canvas_background('black')
timer = sg.create_timer(1000, print_count)
frame.set_draw_handler(draw)
frame.add_button('Rock', click_rock, 150)
frame.add_button('Paper', click_paper, 150)
frame.add_button('Scissors', click_scissors, 150)
frame.add_button('Spock', click_Spock, 150)
frame.add_button('Lizard', click_lizard, 150)
frame.add_button('Retry', click_retry, 150)
frame.add_button('End program', end_program, 150)
timer.start()
frame.start()
