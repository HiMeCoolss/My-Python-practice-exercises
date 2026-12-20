decision = input('Start the program? (Y/N)\n')

if decision.lower() in ('yes', 'y', 'yeah'):
    import SimpleGUICS2Pygame.simpleguics2pygame as sg

    store = 0
    operand = 0
    div_by_0 = False
    message = 'none'
    input_store = False
    input_operand = False
    store_error_message = False
    operand_error_message = False
    button_click_print = False
    click_reset = False

    def swap():
        global store, operand
        store, operand = operand, store

    def add():
        global store
        store += operand

    def sub():
        global store
        store -= operand

    def multi():
        global store
        store *= operand

    def div():
        global store
        store /= operand

    def click_print():
        global button_click_print
        if not button_click_print and (
            not store_error_message and not operand_error_message
        ):
            button_click_print = True
        elif button_click_print == 'resetted':
            button_click_print = 'resetted'

    def click_swap():
        global message, div_by_0
        if not button_click_print:
            message = 'no print yet'
        elif button_click_print and (
            not store_error_message and not operand_error_message
        ):
            swap()
            div_by_0 = False

    def click_add():
        global message, div_by_0
        if not button_click_print:
            message = 'no print yet'
        elif button_click_print and (
            not store_error_message and not operand_error_message
        ):
            add()
            div_by_0 = False

    def click_sub():
        global message, div_by_0
        if not button_click_print:
            message = 'no print yet'
        elif button_click_print and (
            not store_error_message and not operand_error_message
        ):
            div_by_0 = False
            sub()

    def click_multi():
        global message, div_by_0
        if not button_click_print:
            message = 'no print yet'
        elif button_click_print and (
            not store_error_message and not operand_error_message
        ):
            div_by_0 = False
            multi()

    def click_div():
        global div_by_0, message
        if not button_click_print:
            message = 'no print yet'
        elif button_click_print and (
            not store_error_message and not operand_error_message
        ):
            if operand == 0:
                div_by_0 = True
            else:
                div_by_0 = False
                div()

    def click_reset_variables():
        global store, operand, button_click_print, click_reset
        global operand_error_message, store_error_message, message
        global input_store, input_operand, button_click_print, div_by_0
        if button_click_print and (
            not store_error_message and not operand_error_message
        ):
            store, operand = 0, 0
            click_reset = True
            store_error_message = False
            operand_error_message = False
            message = 'none'
            input_store = 'empty'
            input_operand = 'empty'
            button_click_print = 'resetted'
            div_by_0 = False
        elif (
            button_click_print == 'resetted'
            and (not store_error_message and not operand_error_message)
            and (input_store != 'empty' or input_operand != 'empty')
        ):
            store, operand = 0, 0
            click_reset = True
            store_error_message = False
            operand_error_message = False
            message = 'none'
            input_store = 'empty'
            input_operand = 'empty'
            div_by_0 = False

    def enter_store(inp_store):
        global store, input_store, message, store_error_message
        try:
            store = float(inp_store)
            if not input_store:
                input_store = True
                store_error_message = False
            elif input_store == 'empty':
                input_store = 'entered after reset'
                store_error_message = False
        except ValueError:
            message = 'StoreValueError'
            store_error_message = True
            input_store = False

    def enter_operand(inp_operand):
        global operand, input_operand, message, operand_error_message
        try:
            operand = float(inp_operand)
            if not input_operand:
                input_operand = True
                operand_error_message = False
            elif input_operand == 'empty':
                input_operand = 'entered after reset'
                operand_error_message = False
        except ValueError:
            message = 'OperandValueError'
            operand_error_message = True
            input_operand = False

    def num_rounder(num):
        if num == int(num):
            num = int(num)
            return str(num)
        else:
            num = round(num, 8)
            return str(num)

    def end_program():
        frame.stop()

    def draw(canvas):
        # if - elif - else chain 1
        if button_click_print or button_click_print == 'resetted':
            if (not input_store or not input_operand) and (
                input_operand != 'empty' or input_store != 'empty'
            ):
                if message == 'StoreValueError':
                    if click_reset:
                        if operand_error_message or store_error_message:
                            canvas.draw_text(
                                'Store: ' + num_rounder(store), [60, 100], 35, 'white'
                            )
                            canvas.draw_text(
                                'Operand: ' + num_rounder(operand),
                                [60, 200],
                                35,
                                'white',
                            )
                            canvas.draw_text(
                                'Please enter a number, not a word, a mix of both or an empty box.',
                                [60, 300],
                                35,
                                'red',
                            )
                        else:
                            canvas.draw_text(
                                'Store: ' + num_rounder(store), [60, 100], 35, 'white'
                            )
                            canvas.draw_text(
                                'Operand: ' + num_rounder(operand),
                                [60, 200],
                                35,
                                'white',
                            )
                    elif store_error_message:
                        canvas.draw_text(
                            'Store: ' + num_rounder(store), [60, 100], 35, 'white'
                        )
                        canvas.draw_text(
                            'Operand: ' + num_rounder(operand), [60, 200], 35, 'white'
                        )
                        canvas.draw_text(
                            'Please enter a number, not a word, a mix of both or an empty box.',
                            [60, 300],
                            35,
                            'red',
                        )
                    else:
                        canvas.draw_text(
                            'Click a button to perform a calculation.',
                            [60, 100],
                            35,
                            'white',
                        )
                        canvas.draw_text(
                            'Please enter a number, not a word, a mix of both or an empty box.',
                            [60, 200],
                            35,
                            'red',
                        )
                elif message == 'OperandValueError':
                    if click_reset:
                        if operand_error_message or store_error_message:
                            canvas.draw_text(
                                'Store: ' + num_rounder(store), [60, 100], 35, 'white'
                            )
                            canvas.draw_text(
                                'Operand: ' + num_rounder(operand),
                                [60, 200],
                                35,
                                'white',
                            )
                            canvas.draw_text(
                                'Please enter a number, not a word, a mix of both or an empty box.',
                                [60, 300],
                                35,
                                'red',
                            )
                        else:
                            canvas.draw_text(
                                'Store: ' + num_rounder(store), [60, 100], 35, 'white'
                            )
                            canvas.draw_text(
                                'Operand: ' + num_rounder(operand),
                                [60, 200],
                                35,
                                'white',
                            )
                    elif operand_error_message:
                        canvas.draw_text(
                            'Store: ' + num_rounder(store), [60, 100], 35, 'white'
                        )
                        canvas.draw_text(
                            'Operand: ' + num_rounder(operand), [60, 200], 35, 'white'
                        )
                        canvas.draw_text(
                            'Please enter a number, not a word, a mix of both or an empty box.',
                            [60, 300],
                            35,
                            'red',
                        )
                    else:
                        canvas.draw_text(
                            'Click a button to perform a calculation.',
                            [60, 100],
                            35,
                            'white',
                        )
                        canvas.draw_text(
                            'Please enter a number, not a word, a mix of both or an empty box.',
                            [60, 200],
                            35,
                            'red',
                        )
                else:
                    canvas.draw_text(
                        'Click a button to perform a calculation.',
                        [60, 100],
                        35,
                        'white',
                    )
                    canvas.draw_text(
                        'Make sure you press enter after typing in a value, otherwise they will be zero.',
                        [60, 200],
                        35,
                        'red',
                    )
                    canvas.draw_text(
                        'will be zero when clicking print.', [60, 250], 35, 'red'
                    )
            else:
                canvas.draw_text('Store: ' + num_rounder(store), [60, 100], 35, 'white')
                canvas.draw_text(
                    'Operand: ' + num_rounder(operand), [60, 200], 35, 'white'
                )
        elif message == 'no print yet':
            canvas.draw_text(
                'Click a button to perform a calculation.', [60, 100], 35, 'white'
            )
            canvas.draw_text(
                'You must enter the valid values and click print before',
                [60, 200],
                35,
                'red',
            )
            canvas.draw_text('performing any calculations.', [60, 250], 35, 'red')
        elif message == 'StoreValueError':
            if not store_error_message and input_store:
                canvas.draw_text(
                    'Click a button to perform a calculation.', [60, 100], 35, 'white'
                )
                canvas.draw_text('', [60, 200], 35, 'white')
            else:
                canvas.draw_text(
                    'Click a button to perform a calculation.', [60, 100], 35, 'white'
                )
                canvas.draw_text(
                    'Please enter a number, not a word, a mix of both or an empty box',
                    [60, 200],
                    35,
                    'red',
                )
        elif message == 'OperandValueError':
            if not operand_error_message and input_operand:
                canvas.draw_text(
                    'Click a button to perform a calculation.', [60, 100], 35, 'white'
                )
                canvas.draw_text('', [60, 200], 35, 'white')
            else:
                canvas.draw_text(
                    'Click a button to perform a calculation.', [60, 100], 35, 'white'
                )
                canvas.draw_text(
                    'Please enter a number, not a word, a mix of both or an empty box',
                    [60, 200],
                    35,
                    'red',
                )
        else:
            canvas.draw_text(
                'Click a button to perform a calculation.', [60, 100], 35, 'white'
            )
        # if - elif - else chain 2
        if button_click_print and div_by_0:
            canvas.draw_text('You cannot divide by zero.', [60, 300], 35, 'red')
        elif button_click_print and div_by_0 and message == 'no print yet':
            canvas.draw_text('Store: ' + num_rounder(store), [60, 100], 35, 'white')
            canvas.draw_text('Operand: ' + num_rounder(operand), [60, 200], 35, 'white')

    frame = sg.create_frame('Simple calculator', 1000, 800)
    frame.set_draw_handler(draw)
    frame.set_canvas_background('black')
    frame.add_input('Enter store:', enter_store, 150)
    frame.add_input('Enter operand:', enter_operand, 150)
    frame.add_button('Print', click_print, 150)
    frame.add_button('Swap', click_swap, 150)
    frame.add_button('Add', click_add, 150)
    frame.add_button('Sub', click_sub, 150)
    frame.add_button('Multi', click_multi, 150)
    frame.add_button('Div', click_div, 150)
    frame.add_button('Reset store and operand', click_reset_variables, 150)
    frame.add_button('End program', end_program, 150)
    frame.start()

elif decision.lower() in ('n', 'no', 'nah', 'nope'):
    print('Start denied.')
else:
    print('Unrecognized command', '\nStart denied')
