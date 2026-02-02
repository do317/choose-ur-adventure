import tkinter as tk
from tkinter import messagebox
import vlc
import os
import random
import json
import time

SAVE_PATH = "endings_save.json"
ENDINGS = [
    "Boring Ending",
    "Embarrassing Ending",
    "Legendary Ending",
    "Bruh Ending",
    "Mission Passed: Epic Lie",
    "Mission Failed: Respect ---",
    "Mission Passed: Respect +++",
    "Mission Bought: Respect ???",
    "Mission Failed: Respect Cooked"
]
unlocked = set()

try:
    with open(SAVE_PATH) as f:
        unlocked = set(json.load(f))
except:
    unlocked = set()

def clear_endings():
    unlocked.clear()
    if os.path.exists(SAVE_PATH):
        os.remove(SAVE_PATH)
    reset()

instance = vlc.Instance()
player = instance.media_player_new()

def play_video(name):
    path = "assets/"+name
    if not os.path.exists(path):
        messagebox.showerror("error", f"nav video: {name}")
        return
    player.stop()
    media = instance.media_new(path)
    player.set_media(media)
    player.play()
    time.sleep(0.05)

root = tk.Tk()
root.title("Escape The RAG")
root.geometry("900x650")
root.configure(bg="#111")

def clear_screen():
    for w in root.winfo_children():
        w.destroy()

def button(txt, cmd, disabled = False):
    tk.Button(
        root,
        text	= txt,
        command	= None if disabled else cmd,
        width	= 36,
        bg		= "#111" if disabled else "#222",
        fg		= "gray" if disabled else "white",
        relief	= "flat",
        state	= "disabled" if disabled else "normal"
    ).pack(pady=5)
    
def next_button(cmd):
    clear_screen()
    button("Next", cmd)

def ending(name, video):
    unlocked.add(name)
    with open(SAVE_PATH, "w") as f:
        json.dump(list(unlocked), f)
    
    play_video(video)
    next_button(show_credits)
    
def start_screen():
    clear_screen()
    img = tk.PhotoImage(file="assets/start.png").subsample(4, 4)
    lbl = tk.Label(root, image = img, bg = "#111")
    lbl.image = img
    lbl.pack(pady=12)

    button("Stay in classroom", lambda: ending("Boring Ending", "Palikumacities.mp4"))
    button("Check trash bin",	lambda: get_item("weapon", "ierocis.mp4"))
    button("Check teacher desk",lambda: get_item("pen", "pildsplava.mp4"))
    button("Talk to classmate", lambda: get_item("keys", "Atslēgas.mp4"))
    
inventory = set()
def reset():
    inventory.clear()
    start_screen()

def get_item(item, video):
    inventory.add(item)
    play_video(video)
    
    clear_screen()
    button("Go drink water and toilet", drink)
    button("Just go and dont waste time", skip_drink)

def drink():
    inventory.add("money")
    play_video("nauda.mp4")
    next_button(go_down)

def skip_drink():
    play_video("bez neka koridors.mp4")
    next_button(go_down)

def go_down():
    play_video("2sec.mp4")
    
    clear_screen()
    button("Go past", go_past)
    button("Get involved in a fight (60% win)", fight)
    button(
        "Use weapon",
        lambda: ending("Legendary Ending", "www.mp4"),
        disabled = "weapon" not in inventory
    )

def fight():
    if random.random() < 0.6:
        play_video("kulaks(1).mp4")
        next_button(after_fight)
    else:
        ending("Embarrassing Ending", "ember.mp4")

def go_past():
    after_fight()

def after_fight():
    play_video("peck(1).mp4")
    clear_screen()
    button("Go to sports exit", lambda: ending("Bruh Ending", "bruh.mp4"))
    button("Go down", down)

def down():
    play_video("nogajuleja.mp4")
    
    clear_screen()
    button("Buy waffles", 		 buy_waffles, disabled = "money" not in inventory)
    button("Go to locker", 		 locker, disabled= "keys" not in inventory)
    button("Just go get jacket", no_locker)

def buy_waffles():
    inventory.add("waffles")
    play_video("pirkt.mp4")
    next_button(no_locker)

def locker():
    inventory.add("hallpass")
    play_video("atslega.mp4")
    exit_choice()

def no_locker():
    play_video("bezat.mp4")
    exit_choice()

def exit_choice():
    clear_screen()
    button("Main exit", main_exit)
    button("Back exit", back_exit)

def back_exit():
    if "pen" in inventory:
        ending("Mission Passed: Epic Lie", "Pen.mp4")
    else:
        ending("Mission Failed: Respect ---", "failpild.mp4")

def main_exit():
    clear_screen()
    button(
        "Show hall pass",
        lambda: ending("Mission Passed: Respect +++", "atbbeigas(1).mp4"),
        disabled = "hallpass" not in inventory
    )
    button(
        "Bribe with waffles",
        lambda: ending("Mission Bought: Respect ???", "buy.mp4"),
        disabled = "waffles" not in inventory
    )
    button(
        "Try without anything",
        lambda: ending("Mission Failed: Respect Cooked", "cooked.mp4")
    )

def show_credits():
    play_video("titri.mp4")
    clear_screen()
    button("Ending list", ending_list)

def ending_list():
    clear_screen()
    tk.Label(
        root,
        text= "ENDINGS",
        fg	= "white",
        bg	= "#111",
        font= ("Arial", 18, "bold")
    ).pack(pady=12)

    for e in ENDINGS:
        if e in unlocked:
            tk.Label(root, text=f"⭐ {e}", fg = "gold", bg = "#111").pack(anchor="w", padx=200)
        else:
            tk.Label(root, text="⬜ ????????????????", fg = "gray", bg = "#111").pack(anchor="w", padx=200)

    button("Replay", reset)
    button("Clear endings", clear_endings)

reset()
root.mainloop()
