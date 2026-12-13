import random as rd
import SimpleGUICS2Pygame.simpleguics2pygame as sg

#FOOD LIST:
#Buldak
#Noodles and Pho
#Rice with sausages
#Bun bo hue
#Banh mi
#Donuts
#Indomie

message = 'none'
button_click = False
food_number = 'none'
button_click_reset = False
warning = 'none'

def lunch_number():
    global food_number
    food_number = rd.randrange(0, 7)

def food_number_to_name():
    global message
    global food_number
    if food_number == 0:
        message =  'Buldak'
    elif food_number == 1:
        message = 'Mi and pho'
    elif food_number == 2:
        message = 'Rice with sausages'
    elif food_number == 3:
        message = 'Bun bo hue'
    elif food_number == 4:
        message = 'Banh mi'
    elif food_number == 5:
        message = 'Donuts'
    elif food_number == 6:
        message = 'Indomie'
    
def click():
    global button_click
    if button_click == False:
        button_click = True
        lunch_number()
        food_number_to_name()

def click_reset():
    global button_click, food_number, message 
    global button_click_reset, warning
    if button_click_reset == False and button_click == True:
        button_click = 'none'
        food_number = 'none'
        message = 'none'
        button_click_reset = True
        button_click = False
    elif button_click_reset == True:
        warning = 'already resetted'
    
def end_program():
    frame.stop()
    
def draw(canvas):
    if button_click == True:
        canvas.draw_text("Today's lunch is: " +  message + '.', [60, 100], 35, 'white')
        canvas.draw_text('Now go get some ' + message.lower() + ' baby!', 
                         [60, 160], 35, 'white')
    else:
        canvas.draw_text('Click the button to generate a random food!', 
                         [60, 100], 35, 'white')
    if button_click == True and button_click_reset == True and warning == 'already resetted':
        canvas.draw_text('You can only reset your choice once!', [60, 220], 35, 'red')

frame = sg.create_frame('Lunch generator', 1000, 800)
frame.set_canvas_background('black')
frame.set_draw_handler(draw)
frame.add_button('Click here', click, 150) 
frame.add_button("I don't like this choice", click_reset, 150) 
frame.add_button('End program', end_program, 150) 
frame.start()