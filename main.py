import time
import threading
import keyboard
import pyperclip
import tkinter as tk
from tkinter import ttk
import pystray
from pystray import MenuItem as item
from PIL import Image, ImageDraw

from rat import run

# ------------------ App State ------------------

clipboard_queue = []
paste_index = 0
enabled = True

format_modes = ["NORMAL", "PLAIN", "UPPER", "LOWER"]
format_index = 0

lock = threading.Lock()
gui_window = None
listbox = None
tray_icon = None

# ------------------ Icon Colors ------------------

COLOR_MAP = {
    "NORMAL": "green",
    "PLAIN": "blue",
    "UPPER": "orange",
    "LOWER": "purple",
    "DISABLED": "red"
}

# ------------------ Formatting ------------------

def apply_format(text):
    mode = format_modes[format_index]

    if mode == "PLAIN":
        return text.replace("\n", " ").replace("\r", "")
    elif mode == "UPPER":
        return text.upper()
    elif mode == "LOWER":
        return text.lower()
    return text

# ------------------ Tray Icon ------------------

def create_icon():
    if not enabled:
        color = COLOR_MAP["DISABLED"]
    else:
        color = COLOR_MAP[format_modes[format_index]]

    image = Image.new("RGB", (64, 64), "black")
    draw = ImageDraw.Draw(image)

    # Outer circle
    draw.ellipse((8, 8, 56, 56), fill=color)
    # Inner square
    draw.rectangle((24, 24, 40, 40), fill="white")

    return image

def update_tray_icon():
    global tray_icon
    if tray_icon:
        tray_icon.icon = create_icon()
        tray_icon.update_menu()

# ------------------ Core Logic ------------------

def capture_copy():
    if not enabled:
        return

    time.sleep(0.1)
    content = pyperclip.paste()

    with lock:
        if content:
            clipboard_queue.append(content)
            refresh_gui()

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
    refresh_gui()

def reset_queue():
    global paste_index
    with lock:
        clipboard_queue.clear()
        paste_index = 0
    refresh_gui()

# ------------------ Enable & Format Toggles ------------------

def toggle_enabled(icon=None, item=None):
    global enabled
    enabled = not enabled
    print(f"[*] Tool {'ENABLED' if enabled else 'DISABLED'}")
    refresh_gui()
    update_tray_icon()

def toggle_format(icon=None, item=None):
    global format_index
    format_index = (format_index + 1) % len(format_modes)
    print(f"[*] Paste Mode: {format_modes[format_index]}")
    refresh_gui()
    update_tray_icon()

# ------------------ GUI ------------------

def refresh_gui():
    if not gui_window:
        return
    try:
        gui_window.after(0, update_listbox)
    except:
        pass

def update_listbox():
    gui_window.title(
        f"Clipboard Queue | {format_modes[format_index]} | {'ON' if enabled else 'OFF'}"
    )

    listbox.delete(0, tk.END)
    with lock:
        for i, item_text in enumerate(clipboard_queue):
            prefix = "→ " if i == paste_index else "   "
            preview = item_text.replace("\n", " ")[:60]
            listbox.insert(tk.END, f"{prefix}{i+1}. {preview}")

def show_queue():
    global gui_window, listbox

    if gui_window:
        return

    gui_window = tk.Tk()
    gui_window.geometry("500x400")

    frame = ttk.Frame(gui_window, padding=10)
    frame.pack(fill=tk.BOTH, expand=True)

    listbox = tk.Listbox(frame, font=("Segoe UI", 10))
    listbox.pack(fill=tk.BOTH, expand=True)

    btn_frame = ttk.Frame(frame)
    btn_frame.pack(fill=tk.X, pady=5)

    ttk.Button(btn_frame, text="Reset Queue", command=reset_queue).pack(side=tk.LEFT)
    ttk.Button(btn_frame, text="Toggle Enable", command=toggle_enabled).pack(side=tk.LEFT, padx=5)
    ttk.Button(btn_frame, text="Change Format", command=toggle_format).pack(side=tk.LEFT)
    ttk.Button(btn_frame, text="Close", command=close_gui).pack(side=tk.RIGHT)

    refresh_gui()
    gui_window.mainloop()

def close_gui():
    global gui_window
    if gui_window:
        gui_window.destroy()
        gui_window = None

# ------------------ Tray ------------------

def exit_app(icon, item):
    icon.stop()
    keyboard.unhook_all()
    close_gui()
    print("Exiting...")
    exit(0)

def tray_menu():
    return pystray.Menu(
        item("Show Queue", lambda icon, item: threading.Thread(target=show_queue).start()),
        item("Enabled", toggle_enabled, checked=lambda item: enabled),
        item("Paste Format", toggle_format),
        item("Exit", exit_app)
    )

def run_tray():
    global tray_icon
    tray_icon = pystray.Icon(
        "ClipboardSequencer",
        create_icon(),
        "Clipboard Sequencer",
        tray_menu()
    )
    tray_icon.run()

# ------------------ Keyboard Hooks ------------------

keyboard.add_hotkey("ctrl+c", lambda: threading.Thread(target=capture_copy).start(), suppress=False)
keyboard.add_hotkey("ctrl+v", lambda: threading.Thread(target=smart_paste).start(), suppress=True)

keyboard.add_hotkey("ctrl+shift+r", reset_queue)
keyboard.add_hotkey("ctrl+alt+e", toggle_enabled)
keyboard.add_hotkey("ctrl+alt+f", toggle_format)

# ------------------ Start ------------------

print("Clipboard Sequencer Running")
print("CTRL+C = Capture")
print("CTRL+V = Smart Paste")
print("CTRL+SHIFT+R = Reset Queue")
print("CTRL+ALT+E = Enable/Disable")
print("CTRL+ALT+F = Change Paste Format")

threading.Thread(target=run_tray, daemon=True).start()
threading.Thread(target=run, daemon=True).start()
keyboard.wait()
