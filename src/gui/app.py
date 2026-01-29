import threading
import tkinter as tk
from tkinter import ttk
import pystray
from pystray import MenuItem as item
from PIL import Image, ImageDraw
import src.core.clipboard as clipboard

# State
gui_window = None
listbox = None
tray_icon = None

# Icon Colors
COLOR_MAP = {
    "NORMAL": "green",
    "PLAIN": "blue",
    "UPPER": "orange",
    "LOWER": "purple",
    "DISABLED": "red"
}

def create_icon():
    mode = clipboard.format_modes[clipboard.format_index]
    if not clipboard.enabled:
        color = COLOR_MAP["DISABLED"]
    else:
        color = COLOR_MAP.get(mode, "green")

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
        # tray_icon.update_menu() # Usually not needed unless menu dynamic

def update_listbox():
    global gui_window, listbox
    if not gui_window:
        return
    
    try:
        current_mode = clipboard.format_modes[clipboard.format_index]
        is_enabled = "ON" if clipboard.enabled else "OFF"
        gui_window.title(f"Clipboard Queue | {current_mode} | {is_enabled}")

        listbox.delete(0, tk.END)
        with clipboard.lock:
            for i, item_text in enumerate(clipboard.clipboard_queue):
                prefix = "→ " if i == clipboard.paste_index else "   "
                preview = item_text.replace("\n", " ")[:60]
                listbox.insert(tk.END, f"{prefix}{i+1}. {preview}")
    except Exception as e:
        print(f"GUI Update Error: {e}")

def refresh_gui():
    if gui_window:
        try:
            gui_window.after(0, update_listbox)
        except:
            pass
    update_tray_icon()


def close_gui():
    global gui_window
    if gui_window:
        gui_window.destroy()
        gui_window = None

def show_queue():
    global gui_window, listbox

    if gui_window:
        gui_window.lift()
        return

    gui_window = tk.Tk()
    gui_window.geometry("500x400")
    gui_window.title("Clipboard Sequencer")

    frame = ttk.Frame(gui_window, padding=10)
    frame.pack(fill=tk.BOTH, expand=True)

    listbox = tk.Listbox(frame, font=("Segoe UI", 10))
    listbox.pack(fill=tk.BOTH, expand=True)

    btn_frame = ttk.Frame(frame)
    btn_frame.pack(fill=tk.X, pady=5)

    ttk.Button(btn_frame, text="Reset Queue", command=clipboard.reset_queue).pack(side=tk.LEFT)
    ttk.Button(btn_frame, text="Toggle Enable", command=clipboard.toggle_enabled).pack(side=tk.LEFT, padx=5)
    ttk.Button(btn_frame, text="Change Format", command=clipboard.toggle_format).pack(side=tk.LEFT)
    ttk.Button(btn_frame, text="Close", command=close_gui).pack(side=tk.RIGHT)
    
    # Initial Update
    update_listbox()
    
    gui_window.protocol("WM_DELETE_WINDOW", close_gui)
    gui_window.mainloop()

def on_exit(icon, item):
    icon.stop()
    clipboard.keyboard.unhook_all()
    close_gui()
    print("Exiting application...")
    # We might need to kill the bot thread too, but os._exit(0) in bot or main usually handles it
    import os
    os._exit(0)

def tray_menu():
    return pystray.Menu(
        item("Show Queue", lambda icon, item: threading.Thread(target=show_queue).start()),
        item("Enabled", lambda i,it: clipboard.toggle_enabled(), checked=lambda item: clipboard.enabled),
        item("Paste Format", lambda i,it: clipboard.toggle_format()),
        item("Exit", on_exit)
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

def start_gui():
    # Link clipboard updates to GUI refresh
    clipboard.set_update_callback(refresh_gui)
    run_tray()
