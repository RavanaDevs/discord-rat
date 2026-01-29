import time
import threading
import pyperclip
import keyboard

# Global State
clipboard_queue = []
paste_index = 0
enabled = True
format_modes = ["NORMAL", "PLAIN", "UPPER", "LOWER"]
format_index = 0
lock = threading.Lock()

# Callbacks to update GUI
on_update_callback = None

def set_update_callback(callback):
    global on_update_callback
    on_update_callback = callback

def trigger_update():
    if on_update_callback:
        on_update_callback()

def apply_format(text):
    mode = format_modes[format_index]
    if mode == "PLAIN":
        return text.replace("\n", " ").replace("\r", "")
    elif mode == "UPPER":
        return text.upper()
    elif mode == "LOWER":
        return text.lower()
    return text

def capture_copy():
    if not enabled:
        return
    time.sleep(0.1)
    content = pyperclip.paste()
    with lock:
        if content:
            clipboard_queue.append(content)
            trigger_update()

def smart_paste():
    global paste_index
    if not enabled:
        keyboard.send("ctrl+v")
        return

    with lock:
        if paste_index < len(clipboard_queue):
            raw_text = clipboard_queue[paste_index]
            formatted = apply_format(raw_text)
            pyperclip.copy(formatted)
            paste_index += 1
            time.sleep(0.05)
    
    keyboard.send("ctrl+v")
    trigger_update()

def reset_queue():
    global paste_index
    with lock:
        clipboard_queue.clear()
        paste_index = 0
    trigger_update()

def toggle_enabled():
    global enabled
    enabled = not enabled
    print(f"[*] Tool {'ENABLED' if enabled else 'DISABLED'}")
    trigger_update()
    return enabled

def toggle_format():
    global format_index
    format_index = (format_index + 1) % len(format_modes)
    print(f"[*] Paste Mode: {format_modes[format_index]}")
    trigger_update()
    return format_modes[format_index]

def initialize_hooks():
    keyboard.add_hotkey("ctrl+c", lambda: threading.Thread(target=capture_copy).start(), suppress=False)
    keyboard.add_hotkey("ctrl+v", lambda: threading.Thread(target=smart_paste).start(), suppress=True) # suppress default paste
    keyboard.add_hotkey("ctrl+shift+r", reset_queue)
    keyboard.add_hotkey("ctrl+alt+e", toggle_enabled)
    keyboard.add_hotkey("ctrl+alt+f", toggle_format)
    print("Keyboard hooks initialized.")
