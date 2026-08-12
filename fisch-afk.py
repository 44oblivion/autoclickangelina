import time
import threading
import mouse
import keyboard

is_running = False

def clicker():
    while True:
        if is_running:
            mouse.press(button='left')
            time.sleep(1.0) # Зажатие на 1 секунду
            mouse.release(button='left')
            time.sleep(1.0) # Небольшая пауза перед следующим циклом
        else:
            time.sleep(0.1)

def toggle():
    global is_running
    is_running = not is_running
    status = "ВКЛЮЧЕНО" if is_running else "ВЫКЛЮЧЕНО"
    print(f"Статус: {status}")

# Запуск фонового потока для кликера
threading.Thread(target=clicker, daemon=True).start()

print("Автокликер запущен.")
print("Нажмите F6 для старта/паузы.")
print("Нажмите ESC для закрытия программы.")

# Назначение горячей клавиши
keyboard.add_hotkey('F6', toggle)

# Ожидание нажатия ESC для завершения
keyboard.wait('esc')