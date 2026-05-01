import tkinter as tk
from tkinter.filedialog import askopenfilename
import time
import pygame

pygame.init()
pygame.mixer.init()

start_time = 0
paused_time = 0
is_paused = False
current_song = None
playlist = []

def add_song():
    path = askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav *.ogg")])
    if path:
        playlist.append(path)
        song_list.insert(tk.END, path.split("/")[-1])

def show_menu(event):
    song_list.selection_clear(0, tk.END)
    song_list.selection_set(song_list.nearest(event.y))
    menu.post(event.x_root, event.y_root)

def get_current_time():
    if is_paused:
        return paused_time - start_time
    return time.time() - start_time

def play_song():
    global start_time, is_paused, current_song
    sel = song_list.curselection()
    if not sel:
        return
    current_song = playlist[sel[0]]
    pygame.mixer.music.load(current_song)
    pygame.mixer.music.play()
    start_time = time.time()
    is_paused = False

def pause_song():
    global paused_time, is_paused
    pygame.mixer.music.pause()
    paused_time = time.time()
    is_paused = True

def resume_song():
    global start_time, is_paused
    pygame.mixer.music.unpause()
    start_time += time.time() - paused_time
    is_paused = False

def forward():
    global start_time
    new_time = get_current_time() + 5
    pygame.mixer.music.load(current_song)
    pygame.mixer.music.play(start=new_time)
    start_time = time.time() - new_time

def backward():
    global start_time
    new_time = max(0, get_current_time() - 5)
    pygame.mixer.music.load(current_song)
    pygame.mixer.music.play(start=new_time)
    start_time = time.time() - new_time

def volume(val):
    pygame.mixer.music.set_volume(float(val) / 100)

def remove_song():
    sel = song_list.curselection()
    if sel:
        song_list.delete(sel[0])
        playlist.pop(sel[0])

root = tk.Tk()
root.title("Music Player")
root.geometry("420x600")
root.configure(bg="#121212")

title = tk.Label(root, text="🎵 Music Player", font=("Segoe UI", 20, "bold"), bg="#121212", fg="white")
title.pack(pady=10)

btn_frame = tk.Frame(root, bg="#121212")
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="Add Song", command=add_song, bg="#1f1f1f", fg="white", width=10).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Play", command=play_song, bg="#1f1f1f", fg="white", width=10).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Pause", command=pause_song, bg="#1f1f1f", fg="white", width=10).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Resume", command=resume_song, bg="#1f1f1f", fg="white", width=10).grid(row=0, column=3, padx=5)

song_list = tk.Listbox(root, bg="#1e1e1e", fg="white", selectbackground="#00bcd4", font=("Segoe UI", 11))
song_list.pack(fill="both", expand=True, padx=10, pady=10)

song_list.bind("<Button-3>", show_menu)

menu = tk.Menu(root, tearoff=0)
menu.add_command(label="Play", command=play_song)
menu.add_command(label="Remove", command=remove_song)

tk.Button(root, text="-5 sec", command=backward, bg="#1f1f1f", fg="white").pack(pady=2)
tk.Button(root, text="+5 sec", command=forward, bg="#1f1f1f", fg="white").pack(pady=2)

tk.Label(root, text="Volume", bg="#121212", fg="white").pack(pady=5)

tk.Scale(root, from_=0, to=100, orient="horizontal", command=volume,
         bg="#121212", fg="white", troughcolor="#00bcd4").pack(fill="x", padx=15)

root.mainloop()