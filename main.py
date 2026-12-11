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

            with ui.dialog() as dialog, ui.card():
                message = ui.label()
                ui.button('Close', on_click=dialog.close)

            def show_message(greeting: str) -> None:
                message.set_text(f'{greeting}, {name.value.strip() or "there"}!')
                dialog.open()

            def greet() -> None:
                show_message('Hello')

            ui.button('Say hello', on_click=greet)

            def say_goodbye() -> None:
                show_message('Goodbye')

            ui.button('Say goodbye', on_click=say_goodbye)


if __name__ in {'__main__', '__mp_main__'}:
    ui.run(title='NiceGUI Sample', host='127.0.0.1', reload=False, show=False)
