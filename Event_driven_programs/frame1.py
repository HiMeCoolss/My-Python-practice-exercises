import SimpleGUICS2Pygame.simpleguics2pygame as sg

message = "Choose little nigga..."
count = 10
button_clicked = "none"
def click():
    global message
    global button_clicked
    if count > 0 and button_clicked == 'none':
        button_clicked = "correct"
        timer.stop()

def click2():
    global message
    global button_clicked
    if count > 0 and button_clicked == 'none':
        button_clicked = "wrong"
        timer.stop()

def decrement():
    global count
    count -= 1

def print_count():
    decrement()
    print(count)

def draw(canvas):
    if button_clicked == 'wrong':
        canvas.draw_text('Good boy nigga~~', [50, 50], 50, 'red', 'sans-serif')
        canvas.draw_text('You deserve a treat~~', [50, 150], 50, 'red', 'sans-serif')

    elif button_clicked == 'correct':
        canvas.draw_text('Bad boy. You will die nigga.', [50, 50], 50, 'red', 'sans-serif')

    elif count == 0 and button_clicked == 'none':
        canvas.draw_text('Too late nigga, you will die.', [50, 50], 50, 'red', 'sans-serif')
        timer.stop()

    else:
        canvas.draw_text(message, [50, 50], 50, "white", 'sans-serif')
        canvas.draw_text('Mommy or somebody else?', [50, 150], 50, 'white', 'sans-serif')
        canvas.draw_text(str(count), [50, 250], 50, 'white', 'sans-serif')

frame = sg.create_frame("nigga", 1000, 1000)
frame.set_canvas_background('black')
frame.set_draw_handler(draw)
timer = sg.create_timer(1000, print_count)


frame.add_button('somebody else', click, 150)
frame.add_button('mommy', click2, 150)
timer.start()
frame.start()

