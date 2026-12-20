import SimpleGUICS2Pygame.simpleguics2pygame as sg
import random as rd
import time

random_time = 0
button_click_start = False
button_click_react = False
count_done = False
start = 0
end = 0
difference = 0
warning = False
average = 0
click_average = False
react_time = []
average_warning = False

def countdown():
    global random_time, button_click_start, count_done, start
    if button_click_start == True:
        if random_time > 0:
            random_time -= 1
        if random_time == 0:
            f.set_canvas_background('green')
            timer.stop()
            count_done = True
            start = time.perf_counter()

def click_start():
    global random_time, button_click_start, count_done, average_warning
    global end, start, difference, warning, button_click_react, click_average
    if button_click_start == False:
        random_time = rd.randrange(2, 9)
        button_click_start = True
        f.set_canvas_background('red')
        timer.start()
        start = 0
        end = 0
        difference = 0
        warning = False
        button_click_react = False
        click_average = False
        count_done = False
        average_warning = False
    
def click_react():
    global button_click_start, button_click_react, end, difference
    global warning
    if button_click_start and count_done == True and button_click_react == False:
        f.set_canvas_background('black')
        timer.stop()
        button_click_react = True
        end = time.perf_counter()
        difference = (end - start) * 1000
        difference = round(difference, 2)
        react_time.append(difference)
    if button_click_start == True and count_done == False and button_click_react == False:
        warning = True
        button_click_react = True
        f.set_canvas_background('black')
        timer.stop()
        
def calculate_average():
    global average, average_warning, click_average, warning
    if click_average == False and button_click_start == False:
       warning = 'must play first'
    elif click_average == False and button_click_start == True and button_click_react == True:
        if len(react_time) >= 5:
            average = (sum(react_time) / len(react_time))
            average = round(average, 2)
            click_average = True
            average_warning = False
        else:
            average_warning = True
            click_average = 'error'

def click_retry():
    global button_click_start
    if button_click_start == True and button_click_react == True:
        button_click_start = False
        click_start()

def end_program():
    timer.stop()
    f.stop()

def draw(cvs):
    if button_click_start == False and (warning != 'must play first'):
        cvs.draw_text('Click to start!', [100, 100], 35, 'white')
    if button_click_start == True:
        if warning == True:
            cvs.draw_text('You clicked react way too early!', 
                          [100, 100], 35, 'red')
        elif warning == False and button_click_react == False and count_done == False:
            cvs.draw_text('Wait for the green screen...', [100, 100], 35, 'white')
        if count_done and button_click_react == False:
            cvs.draw_text('Click to react!!!!!', [100, 100], 35, 'white')
        if warning == False and count_done == True and button_click_react == True:
            cvs.draw_text('You reacted!!!!!', [100, 100], 35, 'white')
            cvs.draw_text('Result: ' + str(difference) + ' ms.', 
                          [100, 150], 35, 'white')
            cvs.draw_text('Play count: ' + str(len(react_time)), 
                          [100, 200], 35, 'white')
        if average_warning == True and warning == False and click_average == 'error':
            cvs.draw_text('You must play at least 5 times before your average', 
                          [100, 250], 20, 'red')
            cvs.draw_text('is available.', [100, 280], 25, 'red')
        if len(react_time) < 5 and (average_warning == False 
                                    or click_average != 'error'
                                    ) and count_done == True and button_click_react == True:
            if (5 - len(react_time)) == 1:
                cvs.draw_text('You need to play 1 more time before you average reaction time', 
                            [100, 250], 25, 'white')
            else:
                cvs.draw_text('You need to play '
                            + str(5 - len(react_time)) + 
                            ' more times before you average reaction time', 
                            [100, 250], 25, 'white')
            cvs.draw_text('is available.', [100, 280], 25, 'white')
        if len(react_time) == 5 and (average_warning == False or click_average != 'error'
                                     ) and button_click_react == True and count_done == True:
            if click_average:
                cvs.draw_text('Your average reaction time: ' + str(average) + ' ms.', 
                              [100, 250], 25, 'white')
            else:
                cvs.draw_text('Your average reaction time is available!', 
                              [100, 250], 25, 'white')
                cvs.draw_text('Click "Calculate average" for the result.', 
                              [100, 280], 25, 'white')
        if len(react_time) > 5 and (average_warning == False or click_average != 'error'
                                    ) and button_click_react == True and count_done == True:
            if click_average:
                cvs.draw_text('Your average reaction time: ' + str(average) + ' ms.', 
                              [100, 250], 25, 'white')
            else:
                cvs.draw_text('Click calculate average to see your average', 
                              [100, 250], 25, 'white')
                cvs.draw_text('reaction time.', [100, 280], 20, 'white')
    elif warning == 'must play first' and button_click_start == False:
        cvs.draw_text(
            'You must play at least 5 times first, then click average', 
                      [100, 100], 35, 'red')
        cvs.draw_text('to calculate your average.',
                      [100, 150], 35, 'red')
        cvs.draw_text('Now click start to play.', [100, 200], 35, 'red')
    
f = sg.create_frame("Reaction time tester", 1000, 800)
f.set_draw_handler(draw)
f.set_canvas_background('black')
f.add_button('Start', click_start, 150)
f.add_button('React', click_react, 150)
f.add_button('Retry', click_retry, 150)
f.add_button('Calculate average', calculate_average, 150)
timer = sg.create_timer(1000, countdown)
f.add_button('End program', end_program, 150)
f.start()