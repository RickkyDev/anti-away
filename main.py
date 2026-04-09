import time
import threading
import pyautogui
from pynput import mouse, keyboard
import pystray
from PIL import Image, ImageDraw

idleTimeSeconds = 180
spamDurationSeconds = 60
intervalBetweenSpam = 180
keyToPress = "f13"

lastActivityTime = time.time()
running = True

def createImage():
    img = Image.new("RGB", (64, 64), color=(30, 30, 30))
    draw = ImageDraw.Draw(img)
    draw.rectangle((16, 16, 48, 48), fill=(0, 200, 0))
    return img

def notify(title, message, time):
    from plyer import notification
    notification.notify(
        title=title,
        message=message,
        app_name='Anti-Away', # colocar nome do app aqui
        app_icon=None, # colocar path do icone aqui
        timeout=time)

def updateActivity(*args):
    global lastActivityTime
    lastActivityTime = time.time()

def startListeners():
    mouse.Listener(
        on_move=updateActivity,
        on_click=updateActivity,
        on_scroll=updateActivity
    ).start()

    keyboard.Listener(
        on_press=updateActivity
    ).start()

def isUserIdle():
    return (time.time() - lastActivityTime) >= idleTimeSeconds

def spamKey():
    endTime = time.time() + spamDurationSeconds
    notify("Ausencia detectada", "O Anti-Away está mantendo seu PC ativo.", 2)
    while time.time() < endTime and running:
        pyautogui.press(keyToPress)
        time.sleep(2)

def mainLoop():
    global running

    while running:
        if isUserIdle():
            while isUserIdle() and running:
                spamKey()
                time.sleep(intervalBetweenSpam)

        time.sleep(5)

def quitApp(icon, item):
    global running
    running = False
    icon.stop()

def runTray():
    icon = pystray.Icon(
        "AntiIdle",
        createImage(),
        "Anti Idle",
        menu=pystray.Menu(
            pystray.MenuItem("Sair", quitApp)
        )
    )
    icon.run()

notify("Anti-Away iniciado", "O Anti-Away está rodando em segundo plano para manter seu PC ativo.", 5)
startListeners()
threading.Thread(target=mainLoop, daemon=True).start()
runTray()