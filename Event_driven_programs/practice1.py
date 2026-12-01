import SimpleGUICS2Pygame.simpleguics2pygame as simplegui

count = 0
def increment():
    global count
    count += 1

def reset():
    global count
    count = 0

def decrement():
    global count
    count -= 1

def draw(canvas):
    canvas.draw_text(("Current count: " + str(count)), (50, 50), 35, "Red")

def print_count():
    increment()
    print(count)
    
def stop_timer():
    global timer_stopped
    timer.stop()

def continue_timer():
    timer.start()
    
frame = simplegui.create_frame("Counter", 500, 500)
timer = simplegui.create_timer(1000, print_count)
frame.add_button("Increment", increment)
frame.add_button("Decrement", decrement)
frame.add_button("Reset", reset) 
frame.add_button('Stop timer', stop_timer) 
frame.add_button('Continue timer', continue_timer)
frame.set_draw_handler(draw)
frame.set_canvas_background("blue")

timer.start()
frame.start()
