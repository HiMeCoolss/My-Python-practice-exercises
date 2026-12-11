#def pig_latin(word):
    #first = word[0]
   #if first in ("i", "o", "u", "a", "e"):
        #word += "way"
        #return word
    #else:
        #rest = word[1:]
        #rest += first + "ay"
        #return rest

#print(pig_latin("pig"))
#print(pig_latin("hello"))
#print(pig_latin("owl"))

#OR:

import SimpleGUICS2Pygame.simpleguics2pygame as sg

enter_word = False
message = 'none'
inp_word = False

def pig_latin(word):
    return (word[0] == "i" 
            or word[0] == "o" 
            or word[0] == "u" 
            or word[0] == "a" 
            or word[0] == "e")

def test(word):
    global message
    first = word[0]
    if pig_latin(word):
        word += "way"
        return word
    else:
        rest_of_word = word[1:]
        rest_of_word += first + "ay"
        return rest_of_word

def word_input(text):
    global enter_word, message, inp_word
    #if not enter_word:
    if text.isalpha() == False:
        message = 'Invalid'
        enter_word = False
    else:
        enter_word = True
        inp_word = True
        message = test(text)
        
#def click_reset():
    #global enter_word, message, inp_word
    #if not inp_word:
        #message = 'no word yet'
    #else:
        #message = 'none'
        #enter_word = False   
        #inp_word = False
        
def end_program():
    f.stop()

def draw(cvs):
    if enter_word:
        cvs.draw_text(message, [60, 100], 35, 'white')
   #elif message == 'no word yet':
        #cvs.draw_text('You must enter a word before resetting.', [60, 100], 35, 'white')
    elif message == 'Invalid':
        cvs.draw_text('You must not enter a number or leave the box empty.', [60, 100], 35, 'red')
        cvs.draw_text('Please enter a word.', [60, 150], 35, 'red')
    else:
        cvs.draw_text('Enter a word!', [60, 100], 35, 'white')
    
f = sg.create_frame('Pig Latin', 1000, 800)
f.set_draw_handler(draw)
f.set_canvas_background('black')
f.add_input('Enter a word:', word_input, 150)
f.add_button("End program", end_program, 150)
#f.add_button('Reset', click_reset, 150)
f.start()