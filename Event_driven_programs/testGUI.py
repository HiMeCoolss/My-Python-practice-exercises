import SimpleGUICS2Pygame.simpleguics2pygame as simplegui
plus = 0
def plus1():
    global plus
    plus += 1 #HELPER FUNCTION

def event_handler():
    plus1()
    print(plus) #EVENT HANDLER

frame = simplegui.create_frame("Test GUI", 50, 100) #CREATE A FRAME
timer = simplegui.create_timer(1000, event_handler) #REGISTER EVENT HANDLER
timer.start() #START TIMER
frame.start() #START FRAME
