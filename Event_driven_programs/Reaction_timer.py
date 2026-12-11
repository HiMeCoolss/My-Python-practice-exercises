import SimpleGUICS2Pygame.simpleguics2pygame as sg
import random as rd
import time

random_time = rd.randrange(2,6)
button_click_start = False
button_click_react = False
count_done = False

def countdown():
    global random_time, message, button_click_start, count_done
    if button_click_start == True:
        if random_time > 0:
            random_time -= 1
        elif random_time == 0:
            f.set_canvas_background('green')
            timer.stop()
            count_done = True

def click_start():
    global random_time, button_click_start
    if button_click_start == False:
        button_click_start = True
        countdown()
        f.set_canvas_background('red')
    
def click_react():
    global button_click_start, button_click_react
    if button_click_start and count_done == True:
        f.set_canvas_background('black')
        timer.stop()
        button_click_react = True
        
def end_program():
    timer.stop()
    f.stop()

def draw(cvs):
    if button_click_start and count_done == False:
        cvs.draw_text('Wait for the green screen...', [100, 100], 35, 'white')
    elif count_done == False and button_click_start == False:
        cvs.draw_text('Click to start!', [100, 100], 35, 'white')
    if count_done and button_click_react == False:
        cvs.draw_text('Click to react!!!!!', [100, 100], 35, 'white')
    if button_click_react and count_done:
        cvs.draw_text('You reacted!!!', [100, 100], 35, 'white')
    
f = sg.create_frame("Reaction time tester", 1000, 800)
f.set_draw_handler(draw)
f.set_canvas_background('black')
f.add_button('Start', click_start, 150)
f.add_button('React', click_react, 150)
timer = sg.create_timer(1000, countdown)
f.add_button('End program', end_program, 150)
timer.start()
f.start()