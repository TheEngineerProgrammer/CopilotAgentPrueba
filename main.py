from datetime import date

from nicegui import ui


def calculate_age(birth_date: date, today: date) -> int:
    if birth_date > today:
        raise ValueError('Birth date cannot be in the future.')
    return today.year - birth_date.year - (
        (today.month, today.day) < (birth_date.month, birth_date.day)
    )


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
            birth_date = ui.input('Birth date').props('type=date').classes('w-full')
            age_label = ui.label('Enter your birth date to calculate your age.')

            def update_age() -> int | None:
                if not birth_date.value:
                    age_label.set_text('Enter your birth date to calculate your age.')
                    return None
                try:
                    age = calculate_age(date.fromisoformat(birth_date.value), date.today())
                except ValueError:
                    age_label.set_text('Enter a valid birth date that is not in the future.')
                    return None
                age_label.set_text(f'Age: {age}')
                return age

            birth_date.on_value_change(update_age)

            with ui.dialog() as dialog, ui.card():
                message = ui.label()
                ui.button('Close', on_click=dialog.close)

            def show_message(greeting: str, age: int | None = None) -> None:
                full_name = ' '.join(part for part in (name.value.strip(), last_name.value.strip()) if part)
                suffix = f', your age is {age}' if age is not None else ''
                message.set_text(f'{greeting}, {full_name or "there"}{suffix}!')
                dialog.open()

            def greet() -> None:
                age = update_age()
                if age is None:
                    ui.notify('Please enter a valid birth date that is not in the future.', type='warning')
                    return
                show_message('Hello', age)

            ui.button('Say hello', on_click=greet)

            def say_goodbye() -> None:
                show_message('Goodbye')

            ui.button('Say goodbye', on_click=say_goodbye)


if __name__ in {'__main__', '__mp_main__'}:
    ui.run(title='NiceGUI Sample', host='127.0.0.1', reload=False, show=False)
