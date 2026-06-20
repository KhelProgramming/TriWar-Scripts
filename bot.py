import tkinter as tk
import pyautogui
import time
import threading
import os

is_running = False

def wait_and_click(image_name):
    image_path = os.path.join('images', image_name) 
    
    while is_running:
        try:
            location = pyautogui.locateCenterOnScreen(image_path, confidence=0.8)
            if location is not None:
                pyautogui.click(location)
                break
        except:
            pass
        time.sleep(0.5)

def wait_until_visible(image_name):
    image_path = os.path.join('images', image_name)
    while is_running:
        try:
            location = pyautogui.locateOnScreen(image_path, confidence=0.8)
            if location is not None:
                break
        except:
            pass
        time.sleep(0.5)

def bot_pipeline():
    global is_running
    while is_running:
        wait_and_click('war_button.png')
        if not is_running: break
        
        wait_and_click('arena_enter.png')
        if not is_running: break
        
        wait_until_visible('arena_score.png')
        if not is_running: break
        
        wait_and_click('arena_auto_button.png')
        if not is_running: break
        
        wait_until_visible('arena_begins_banner.png')
        if not is_running: break
        
        # Clicking the center to run
        pyautogui.click(x=960, y=400) 

        for _ in range(195):
            if not is_running:
                break
            time.sleep(1)

def start_bot():
    global is_running
    if not is_running:
        is_running = True
        status_label.config(text="Status: RUNNING", fg="green")
        threading.Thread(target=bot_pipeline, daemon=True).start()

def stop_bot():
    global is_running
    is_running = False # This flips the master switch off
    status_label.config(text="Status: STOPPED", fg="red")

# ==========================================
#         THE FLOATING WINDOW (GUI)
# ==========================================
root = tk.Tk()
root.title("Arena Bot")
root.geometry("200x120")
root.attributes('-topmost', True) # This forces the window to float on top of the game!

# Status Text
status_label = tk.Label(root, text="Status: STOPPED", fg="red", font=("Arial", 10, "bold"))
status_label.pack(pady=5)

# Start Button
start_btn = tk.Button(root, text="▶ START", bg="lightgreen", command=start_bot, width=15)
start_btn.pack(pady=2)

# Stop Button
stop_btn = tk.Button(root, text="⏹ STOP", bg="lightcoral", command=stop_bot, width=15)
stop_btn.pack(pady=2)

root.mainloop()