from nicegui import ui


@ui.page('/')
def index() -> None:
    with ui.column().classes('w-full items-center p-8'):
        with ui.card().classes('w-full max-w-lg p-8'):
            ui.label('Hello, NiceGUI!').classes('text-3xl font-bold')
            ui.label('A simple website built entirely with Python.').classes(
                'text-gray-600'
            )
            name = ui.input('Your name', placeholder='Enter your name').classes('w-full')
            last_name = ui.input('Your last name', placeholder='Enter your last name').classes('w-full')

            with ui.dialog() as dialog, ui.card():
                message = ui.label()
                ui.button('Close', on_click=dialog.close)

            def show_message(greeting: str) -> None:
                full_name = ' '.join(part for part in (name.value.strip(), last_name.value.strip()) if part)
                message.set_text(f'{greeting}, {full_name or "there"}!')
                dialog.open()

            def greet() -> None:
                show_message('Hello')

            ui.button('Say hello', on_click=greet)

            def say_goodbye() -> None:
                show_message('Goodbye')

            ui.button('Say goodbye', on_click=say_goodbye)


if __name__ in {'__main__', '__mp_main__'}:
    ui.run(title='NiceGUI Sample', host='127.0.0.1', reload=False, show=False)
