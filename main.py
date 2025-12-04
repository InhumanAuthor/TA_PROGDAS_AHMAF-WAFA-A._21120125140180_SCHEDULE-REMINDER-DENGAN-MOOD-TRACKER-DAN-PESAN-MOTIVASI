import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkcalendar import DateEntry
import datetime
import os
import sys
import random
import threading
import json
import pystray
from pystray import MenuItem as item
from PIL import Image, ImageDraw

try:
    import pygame
    pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=4096)
    pygame.mixer.init()
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False

try:
    import winsound
except ImportError:
    winsound = None

try:
    from ctypes import windll
    windll.shcore.SetProcessDpiAwareness(1)
except:
    pass

COLORS = {
    "bg_app": "#F0F2F5",
    "sidebar": "#FFFFFF",
    "primary": "#4E73DF",
    "danger": "#E74A3B",
    "text_dark": "#2E3A59",
    "white": "#FFFFFF",
    "popup_bg": "#FFFFFF",
    "popup_border": "#4E73DF"
}

FONTS = {
    "h1": ("Segoe UI", 18, "bold"),
    "h2": ("Segoe UI", 12, "bold"),
    "body": ("Segoe UI", 11),
    "small": ("Segoe UI", 9),
    "popup_title": ("Segoe UI", 14, "bold"),
    "popup_msg": ("Segoe UI", 11),
    "emoji_large": ("Segoe UI Emoji", 72)
}

DATA_FILE = "scheduler_data.json"

MOOD_EMOJIS = {
    "Senang": "😊",
    "Biasa": "😐",
    "Sedih": "😢",
    "Stres": "😫",
    "Netral": "😶"
}

QUOTES_DATA = {
"Senang": [
        "\"Carpe diem. Seize the day, boys. Make your lives extraordinary.\" (Dead Poets Society)",
        "\"To infinity and beyond!\" (Toy Story)",
        "\"Life moves pretty fast. If you don't stop and look around, you could miss it.\" (Ferris Bueller's Day Off)",
        "\"I'm the king of the world!\" (Titanic)",
        "\"Hakuna Matata! It means no worries for the rest of your days.\" (The Lion King)",
        "\"Adventure is out there!\" (Up)",
        "\"Just keep swimming!\" (Finding Nemo)",
        "\"You must be the change you wish to see in the world.\" (Gandhi)",
        "\"Today is a good day to have a good day.\" (The Hunchback of Notre Dame)",
        "\"There is no secret ingredient. It’s just you.\" (Kung Fu Panda)",
        "\"Even miracles take a little time.\" (Cinderella)",
        "\"You control your destiny -- you don't need magic to do it.\" (Brave)",
        "\"Chewie, we're home.\" (Star Wars: The Force Awakens)",
        "\"Go ahead, make my day.\" (Sudden Impact)",
        "\"Show me the money!\" (Jerry Maguire)",
        "\"I feel the need... the need for speed!\" (Top Gun)",
        "\"Great, kid. Don't get cocky.\" (Star Wars: A New Hope)",
        "\"You're gonna hear me roar!\" (Katy Perry: Part of Me)",
        "\"This is the beginning of a beautiful friendship.\" (Casablanca)",
        "\"Keep moving forward.\" (Meet the Robinsons)",
        "\"Everything is awesome!\" (The Lego Movie)",
        "\"Smile, my boy. It's sunrise.\" (Night at the Museum)",
        "\"The cold never bothered me anyway.\" (Frozen)",
        "\"Put on a happy face.\" (Joker)",
        "\"It's a beautiful day in the neighborhood.\" (A Beautiful Day in the Neighborhood)",
        "\"You can fly! You can fly! You can fly!\" (Peter Pan)",
        "\"Happiness can be found even in the darkest of times, if one only remembers to turn on the light.\" (Harry Potter)",
        "\"Oh, look at that! I've been impaled.\" (Frozen)",
        "\"Siiiiiing!\" (Sing)",
        "\"Be our guest!\" (Beauty and the Beast)"
    ],
    "Biasa": [
        "\"Life is like a box of chocolates. You never know what you're gonna get.\" (Forrest Gump)",
        "\"Just keep swimming.\" (Finding Nemo)",
        "\"Great men are not born great, they grow great.\" (The Godfather)",
        "\"Keep your friends close, but your enemies closer.\" (The Godfather II)",
        "\"May the Force be with you.\" (Star Wars)",
        "\"It's not our abilities that show what we truly are. It is our choices.\" (Harry Potter)",
        "\"Do. Or do not. There is no try.\" (Star Wars: Empire Strikes Back)",
        "\"A wizard is never late, nor is he early. He arrives precisely when he means to.\" (LOTR)",
        "\"All we have to decide is what to do with the time that is given to us.\" (LOTR)",
        "\"The flower that blooms in adversity is the most rare and beautiful of all.\" (Mulan)",
        "\"Your focus determines your reality.\" (Star Wars)",
        "\"The past can hurt. But the way I see it, you can either run from it, or learn from it.\" (The Lion King)",
        "\"Yesterday is history, tomorrow is a mystery, but today is a gift. That is why it is called the present.\" (Kung Fu Panda)",
        "\"It is not who I am underneath, but what I do that defines me.\" (Batman Begins)",
        "\"With great power comes great responsibility.\" (Spider-Man)",
        "\"Sometimes the right path is not the easiest one.\" (Pocahontas)",
        "\"If you focus on what you left behind, you will never be able to see what lies ahead.\" (Ratatouille)",
        "\"Our fate lives within us. You only have to be brave enough to see it.\" (Brave)",
        "\"Real courage is when you know you're licked before you begin, but you begin anyway.\" (To Kill a Mockingbird)",
        "\"It's what you do right now that makes a difference.\" (Black Hawk Down)",
        "\"Don't let anyone ever make you feel like you don't deserve what you want.\" (10 Things I Hate About You)",
        "\"Strange, isn't it? Each man's life touches so many other lives.\" (It's a Wonderful Life)",
        "\"You can't live your life for other people. You've got to do what's right for you.\" (The Notebook)",
        "\"It does not do to dwell on dreams and forget to live.\" (Harry Potter)",
        "\"The hardest choices require the strongest wills.\" (Avengers: Infinity War)",
        "\"We accept the love we think we deserve.\" (The Perks of Being a Wallflower)",
        "\"Don't dream it, be it.\" (The Rocky Horror Picture Show)",
        "\"Sometimes it is the people no one imagines anything of who do the things that no one can imagine.\" (The Imitation Game)",
        "\"I am the master of my fate, I am the captain of my soul.\" (Invictus)",
        "\"There's no place like home.\" (The Wizard of Oz)",
        "\"Hope is a good thing, maybe the best of things, and no good thing ever dies.\" (Shawshank Redemption)"
    ],
    "Sedih": [
        "\"After all, tomorrow is another day.\" (Gone with the Wind)",
        "\"The night is darkest just before the dawn. And I promise you, the dawn is coming.\" (The Dark Knight)",
        "\"Oh yes, the past can hurt. But you can either run from it, or learn from it.\" (The Lion King)",
        "\"It is not our abilities that show what we truly are… it is our choices.\" (Harry Potter)",
        "\"You is kind. You is smart. You is important.\" (The Help)",
        "\"Don't give up. I believe in you all. A person's a person, no matter how small!\" (Horton Hears a Who!)",
        "\"Bad times are just times that are bad.\" (Animal Crossing Movie)",
        "\"It’s okay to lose to opponent. It’s never okay to lose to fear.\" (Cobra Kai)",
        "\"The sun will come out tomorrow.\" (Annie)",
        "\"Even the darkest night will end and the sun will rise.\" (Les Misérables)",
        "\"It's only a passing thing, this shadow. Even darkness must pass.\" (LOTR)",
        "\"You are braver than you believe, stronger than you seem, and smarter than you think.\" (Winnie the Pooh)",
        "\"Don't let the sadness of your past and the fear of your future ruin the happiness of your present.\" (Kung Fu Panda)",
        "\"When you're feeling down, do what I do. Just keep swimming.\" (Finding Nemo)",
        "\"Pain is temporary. It may last a minute, or an hour, or a day, or a year, but eventually it will subside.\" (Lance Armstrong biopic)",
        "\"We fall so that we can learn to pick ourselves up.\" (Batman Begins)",
        "\"Every champion was once a contender that refused to give up.\" (Rocky)",
        "\"Don't ever let somebody tell you you can't do something.\" (The Pursuit of Happyness)",
        "\"Look at the stars. The great kings of the past look down on us from those stars.\" (The Lion King)",
        "\"Nobody puts Baby in a corner.\" (Dirty Dancing)",
        "\"Hope is not a strategy. But it is a necessity.\" (Deepwater Horizon)",
        "\"Remember who you are.\" (The Lion King)",
        "\"What we do in life echoes in eternity.\" (Gladiator)",
        "\"Death is just another path, one that we all must take.\" (LOTR)",
        "\"Love is the one thing that transcends time and space.\" (Interstellar)",
        "\"I will be right here.\" (E.T.)",
        "\"Take her to the moon for me.\" (Inside Out)",
        "\"It’s not your fault.\" (Good Will Hunting)",
        "\"Keep your head up.\" (Freedom Writers)"
    ],
    "Stres": [
        "\"Why so serious?\" (The Dark Knight)",
        "\"It's not who I am underneath, but what I do that defines me.\" (Batman Begins)",
        "\"Do, or do not. There is no try.\" (Star Wars: Empire Strikes Back)",
        "\"Sometimes the right path is not the easiest one.\" (Pocahontas)",
        "\"Get busy living, or get busy dying.\" (The Shawshank Redemption)",
        "\"Fear is the path to the dark side.\" (Star Wars)",
        "\"Just breathe.\" (Ever After)",
        "\"Panic is not a strategy.\" (Jason Bourne)",
        "\"Keep calm and carry on.\" (The King's Speech)",
        "\"There's no crying in baseball!\" (A League of Their Own)",
        "\"Snap out of it!\" (Moonstruck)",
        "\"You're gonna need a bigger boat.\" (Jaws)",
        "\"I can do this all day.\" (Captain America)",
        "\"It ain't about how hard you hit. It's about how hard you can get hit and keep moving forward.\" (Rocky Balboa)",
        "\"Nobody is gonna hit as hard as life.\" (Rocky Balboa)",
        "\"Pain heals. Chicks dig scars. Glory lasts forever.\" (The Replacements)",
        "\"If you're going through hell, keep going.\" (Darkest Hour)",
        "\"The only thing we have to fear is fear itself.\" (Harry Potter)",
        "\"Sometimes you gotta run before you can walk.\" (Iron Man)",
        "\"Focus. Speed. I am speed.\" (Cars)",
        "\"One step at a time. One punch at a time. One round at a time.\" (Creed)",
        "\"Calm down, Doctor! Now's not the time for fear. That comes later.\" (The Dark Knight Rises)",
        "\"Everything will be okay in the end. If it's not okay, it's not the end.\" (The Best Exotic Marigold Hotel)",
        "\"Breathe. Just breathe.\" (Star Wars: The Last Jedi)",
        "\"Clear your mind must be, if you are to discover the real villains of this plot.\" (Star Wars)",
        "\"Do not pity the dead, Harry. Pity the living, and, above all those who live without love.\" (Harry Potter)",
        "\"Success is not final, failure is not fatal: it is the courage to continue that counts.\" (Darkest Hour)",
        "\"A smooth sea never made a skilled sailor.\" (Motivational)",
        "\"Hard work betrays none.\" (Haikyuu!!)",
        "\"Don't think. Do.\" (Top Gun: Maverick)",
        "\"Wax on, wax off. Breath in, breath out.\" (Karate Kid)",
        "\"This too shall pass.\" (Various)"
    ],
    "Netral": [
        "\"I'll be back.\" (Terminator)",
        "\"Adventure is out there!\" (Up)",
        "\"Houston, we have a problem.\" (Apollo 13)",
        "\"Elementary, my dear Watson.\" (Sherlock Holmes)",
        "\"To be or not to be.\" (Hamlet)",
        "\"Frankly, my dear, I don't give a damn.\" (Gone with the Wind)",
        "\"Toto, I've a feeling we're not in Kansas anymore.\" (The Wizard of Oz)",
        "\"Bond. James Bond.\" (Dr. No)",
        "\"You talkin' to me? (Taxi Driver)",
        "\"Hasta la vista, baby.\" (Terminator 2)",
        "\"You're a wizard, Harry.\" (Harry Potter)",
        "\"I am your father.\" (Star Wars)",
        "\"E.T. phone home.\" (E.T.)",
        "\"There's no place like home.\" (The Wizard of Oz)",
        "\"I see dead people.\" (The Sixth Sense)",
        "\"Winter is coming.\" (Game of Thrones)",
        "\"Avengers, assemble!\" (Avengers: Endgame)",
        "\"I am Iron Man.\" (Avengers: Endgame)",
        "\"Wakanda Forever!\" (Black Panther)",
        "\"Run, Forrest, Run!\" (Forrest Gump)",
        "\"My precious.\" (LOTR)",
        "\"Magic mirror on the wall, who is the fairest one of all?\" (Snow White)",
        "\"A martini. Shaken, not stirred.\" (Goldfinger)",
        "\"Say 'hello' to my little friend!\" (Scarface)",
        "\"Here's looking at you, kid.\" (Casablanca)",
        "\"Roads? Where we're going we don't need roads.\" (Back to the Future)",
        "\"Showtime!\" (The Incredibles)",
        "\"Ready player one.\" (Ready Player One)",
        "\"Game over, man!\" (Aliens)",
        "\"Let the games begin.\" (The Hunger Games)",
        "\"Time is money.\" (Wall Street)"
    ]
}

class ModernAlarmPopup(tk.Toplevel):
    def __init__(self, parent, title, message, on_close_callback):
        super().__init__(parent)
        self.on_close_callback = on_close_callback
        
        self.overrideredirect(True) 
        self.attributes('-topmost', True) 
        
        w, h = 400, 200
        screen_w = self.winfo_screenwidth()
        screen_h = self.winfo_screenheight()
        x = (screen_w/2) - (w/2)
        y = (screen_h/2) - (h/2)
        self.geometry(f'{w}x{h}+{int(x)}+{int(y)}')
        
        main_frame = tk.Frame(self, bg=COLORS["popup_bg"], highlightbackground=COLORS["popup_border"], highlightthickness=2)
        main_frame.pack(fill="both", expand=True)
        
        tk.Frame(main_frame, bg=COLORS["primary"], height=10).pack(fill="x")

        tk.Label(main_frame, text=title, font=FONTS["popup_title"], 
                 bg=COLORS["popup_bg"], fg=COLORS["primary"]).pack(pady=(20, 5))
        
        tk.Label(main_frame, text=message, font=FONTS["popup_msg"], 
                 bg=COLORS["popup_bg"], fg=COLORS["text_dark"], wraplength=350).pack(pady=10)

        btn = tk.Button(main_frame, text="SAYA MENGERTI", font=("Segoe UI", 9, "bold"),
                        bg=COLORS["primary"], fg="white", relief="flat", cursor="hand2",
                        command=self.close_popup, padx=15, pady=5)
        btn.pack(side="bottom", pady=20)

    def close_popup(self):
        if self.on_close_callback:
            self.on_close_callback()
        self.destroy()

class TaskItem:
    def __init__(self, judul, tgl, jam, status="Pending"):
        self.__judul = judul
        self.__tgl = tgl
        self.__jam = jam
        self.__status = status

    def set_status(self, new_status): self.__status = new_status
    def get_judul(self): return self.__judul
    def get_tgl(self): return self.__tgl
    def get_jam(self): return self.__jam
    def get_status(self): return self.__status
    
    def get_row_data(self):
        return (self.__tgl, self.__jam, self.__judul, self.__status)

    def to_dict(self):
        return {
            "judul": self.__judul,
            "tgl": self.__tgl,
            "jam": self.__jam,
            "status": self.__status
        }

class SmartSchedulerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Wafly")
        self.root.geometry("1000x700")
        self.root.configure(bg=COLORS["bg_app"])
        self.root.protocol('WM_DELETE_WINDOW', self.minimize_to_tray)

        self.tasks = [] 
        self.history_stack = [] 
        self.current_mood = "Netral"
        self.custom_sound_path = None
        self.tray_icon = None

        self.load_data()

        self.setup_styles()
        self.setup_ui()
        
        self.refresh_treeview_status()
        self.update_history()
        
        self.update_mood_ui()

        self.check_alarm()

    def save_data(self):
        data_to_save = {
            "mood": self.current_mood,
            "history": self.history_stack,
            "sound_path": self.custom_sound_path,
            "tasks": [t.to_dict() for t in self.tasks]
        }
        try:
            with open(DATA_FILE, "w") as f:
                json.dump(data_to_save, f, indent=4)
        except Exception as e:
            print(f"Error saving data: {e}")

    def load_data(self):
        if not os.path.exists(DATA_FILE):
            return

        try:
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                
                self.current_mood = data.get("mood", "Netral")
                self.history_stack = data.get("history", [])
                self.custom_sound_path = data.get("sound_path", None)
                
                task_list = data.get("tasks", [])
                self.tasks = []
                for t in task_list:
                    new_task = TaskItem(t["judul"], t["tgl"], t["jam"], t["status"])
                    self.tasks.append(new_task)
        except Exception as e:
            print(f"Error loading data: {e}")

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview", background="white", foreground=COLORS["text_dark"], rowheight=30, font=FONTS["body"])
        style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"), background="white")
        style.configure("TNotebook", background=COLORS["bg_app"], borderwidth=0)
        style.configure("TNotebook.Tab", font=FONTS["body"], padding=[10, 5])

    def setup_ui(self):
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        self.sidebar = tk.Frame(self.root, bg=COLORS["sidebar"], width=250)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.pack_propagate(False)

        tk.Label(self.sidebar, text="Wafly", font=("Segoe UI", 32, "bold"), 
                 bg=COLORS["sidebar"], fg=COLORS["primary"]).pack(pady=(40, 40))

        self.create_sidebar_btn("Jadwal Tugas", lambda: self.show_frame(self.frame_schedule))
        self.create_sidebar_btn("Mood & Quotes", lambda: self.show_frame(self.frame_mood))
        self.create_sidebar_btn("Riwayat", lambda: self.show_frame(self.frame_history))

        tk.Frame(self.sidebar, bg="#E0E0E0", height=1).pack(fill="x", padx=20, pady=20)

        self.btn_sound = tk.Button(self.sidebar, text="Pilih Alarm (MP3)", font=FONTS["body"], 
                                   bg="#F8F9FC", fg=COLORS["text_dark"], relief="flat", cursor="hand2",
                                   command=self.select_sound_file)
        self.btn_sound.pack(fill="x", padx=20, pady=5, ipady=5)

        sound_text = "Suara: Default"
        if self.custom_sound_path:
            sound_text = f"Suara: {os.path.basename(self.custom_sound_path)[:15]}..."
            
        self.lbl_sound_status = tk.Label(self.sidebar, text=sound_text, font=("Segoe UI", 9), bg=COLORS["sidebar"], fg="gray")
        self.lbl_sound_status.pack(anchor="w", padx=25)

        self.lbl_mood_status = tk.Label(self.sidebar, text=f"Mood: {self.current_mood}", font=FONTS["body"], bg=COLORS["sidebar"], fg=COLORS["text_dark"])
        self.lbl_mood_status.pack(side="bottom", pady=30)

        self.main_area = tk.Frame(self.root, bg=COLORS["bg_app"])
        self.main_area.grid(row=0, column=1, sticky="nsew")
        self.main_area.grid_rowconfigure(0, weight=1)
        self.main_area.grid_columnconfigure(0, weight=1)

        self.frame_schedule = self.create_schedule_page()
        self.frame_mood = self.create_mood_page()
        self.frame_history = self.create_history_page()

        self.show_frame(self.frame_schedule)

    def create_sidebar_btn(self, text, command):
        btn = tk.Button(self.sidebar, text=text, font=FONTS["body"], bg=COLORS["sidebar"], 
                        fg=COLORS["text_dark"], relief="flat", anchor="w", cursor="hand2", padx=20, command=command)
        btn.pack(fill="x", pady=2, ipady=8)

    def show_frame(self, frame): frame.tkraise()

    def create_schedule_page(self):
        frame = tk.Frame(self.main_area, bg=COLORS["bg_app"])
        frame.grid(row=0, column=0, sticky="nsew")
        
        tk.Label(frame, text="Jadwal Tugas", font=FONTS["h1"], bg=COLORS["bg_app"], fg=COLORS["text_dark"]).pack(anchor="w", padx=30, pady=(30, 20))
        
        card = tk.Frame(frame, bg="white", padx=20, pady=20)
        card.pack(fill="x", padx=30)

        tk.Label(card, text="Judul Tugas:", bg="white", font=("Segoe UI", 10)).grid(row=0, column=0, sticky="w")
        self.entry_task = tk.Entry(card, font=FONTS["body"], bg="#F8F9FC", relief="flat", highlightthickness=1, highlightbackground="#ddd")
        self.entry_task.grid(row=1, column=0, padx=(0, 10), pady=5, ipady=5, sticky="ew")

        tk.Label(card, text="Tanggal:", bg="white", font=("Segoe UI", 10)).grid(row=0, column=1, sticky="w")
        self.cal_entry = DateEntry(card, width=12, background=COLORS["primary"], foreground='white', borderwidth=0, date_pattern='yyyy-mm-dd', font=FONTS["body"])
        self.cal_entry.grid(row=1, column=1, padx=(0, 10), pady=5, ipady=5)

        tk.Label(card, text="Jam (HH:MM):", bg="white", font=("Segoe UI", 10)).grid(row=0, column=2, sticky="w")
        self.entry_time = tk.Entry(card, font=FONTS["body"], width=10, bg="#F8F9FC", relief="flat", highlightthickness=1, highlightbackground="#ddd")
        self.entry_time.grid(row=1, column=2, padx=(0, 10), pady=5, ipady=5)
        self.entry_time.insert(0, (datetime.datetime.now() + datetime.timedelta(minutes=1)).strftime("%H:%M"))

        tk.Button(card, text="Simpan", bg=COLORS["primary"], fg="white", font=FONTS["h2"], relief="flat", cursor="hand2", command=self.add_task).grid(row=1, column=3, padx=10, pady=5, sticky="ew")
        
        card.columnconfigure(0, weight=2)

        tree_frame = tk.Frame(frame, bg="white")
        tree_frame.pack(fill="both", expand=True, padx=30, pady=20)
        self.tree = ttk.Treeview(tree_frame, columns=("Tgl", "Jam", "Judul", "Status"), show="headings")
        for col in ("Tgl", "Jam", "Judul", "Status"): self.tree.heading(col, text=col)
        self.tree.pack(fill="both", expand=True)

        tk.Button(frame, text="Hapus Terpilih", bg=COLORS["danger"], fg="white", font=FONTS["body"], relief="flat", command=self.delete_task).pack(anchor="e", padx=30, pady=10)
        return frame

    def create_mood_page(self):
        frame = tk.Frame(self.main_area, bg=COLORS["bg_app"])
        frame.grid(row=0, column=0, sticky="nsew")
        center = tk.Frame(frame, bg=COLORS["bg_app"])
        center.place(relx=0.5, rely=0.5, anchor="center")
        
        tk.Label(center, text="Apa yang kamu rasakan?", font=("Segoe UI", 20, "bold"), bg=COLORS["bg_app"]).pack(pady=(0, 20))

        self.lbl_big_emoji = tk.Label(center, text="😶", font=FONTS["emoji_large"], bg=COLORS["bg_app"], fg=COLORS["text_dark"])
        self.lbl_big_emoji.pack(pady=(0, 20))

        btn_frame = tk.Frame(center, bg=COLORS["bg_app"])
        btn_frame.pack()
        
        moods = [("Senang", "#1CC88A"), ("Biasa", "#858796"), ("Sedih", "#4E73DF"), ("Stres", "#E74A3B")]
        for m, c in moods:
            tk.Button(btn_frame, text=m, bg=c, fg="white", font=FONTS["body"], width=15, height=2, relief="flat",
                      command=lambda m=m: self.process_mood(m)).pack(side="left", padx=10)
        
        self.lbl_quote = tk.Label(center, text="Pilih mood di atas...", font=("Segoe UI", 12, "italic"), bg=COLORS["bg_app"], wraplength=600)
        self.lbl_quote.pack(pady=40)
        return frame

    def create_history_page(self):
        frame = tk.Frame(self.main_area, bg=COLORS["bg_app"])
        frame.grid(row=0, column=0, sticky="nsew")
        tk.Label(frame, text="Riwayat Aktivitas (LIFO)", font=FONTS["h1"], bg=COLORS["bg_app"]).pack(anchor="w", padx=30, pady=30)
        
        self.log_box = tk.Text(frame, font=("Consolas", 11), bg="white", height=15, relief="flat", padx=10, pady=10)
        self.log_box.pack(fill="both", expand=True, padx=30)
        self.log_box.config(state="disabled")
        
        btn_frame = tk.Frame(frame, bg=COLORS["bg_app"])
        btn_frame.pack(pady=20)

        tk.Button(btn_frame, text="Undo (Batalkan)", bg="#F6C23E", fg="white", font=FONTS["body"], relief="flat", command=self.pop_stack).pack(side="left", padx=5)
        tk.Button(btn_frame, text="Hapus Semua", bg=COLORS["danger"], fg="white", font=FONTS["body"], relief="flat", command=self.clear_all_history).pack(side="left", padx=5)

        return frame

    def update_mood_ui(self):
        emoji_kecil = MOOD_EMOJIS.get(self.current_mood, "")
        self.lbl_mood_status.config(text=f"Mood: {emoji_kecil}")
        emoji = MOOD_EMOJIS.get(self.current_mood, "😶")
        self.lbl_big_emoji.config(text=emoji)

        if self.current_mood in QUOTES_DATA:
             quote = random.choice(QUOTES_DATA[self.current_mood])
             self.lbl_quote.config(text=quote)

    def select_sound_file(self):
        path = filedialog.askopenfilename(filetypes=[("Audio", "*.mp3 *.wav *.ogg")])
        if path:
            self.custom_sound_path = path
            self.lbl_sound_status.config(text=f"Suara: {os.path.basename(path)[:15]}...")
            try:
                if PYGAME_AVAILABLE:
                    pygame.mixer.music.load(path)
                    pygame.mixer.music.play()
                    self.root.after(3000, pygame.mixer.music.stop)
            except: pass

    def add_task(self):
        judul = self.entry_task.get()
        tgl = str(self.cal_entry.get_date())
        jam = self.entry_time.get()

        if not judul or not jam: return messagebox.showwarning("Info", "Data belum lengkap")
        
        try:
            datetime.datetime.strptime(jam, "%H:%M")
        except ValueError:
            return messagebox.showwarning("Format Salah", "Jam harus format HH:MM\nContoh: 07:30 atau 14:00")

        if "Stres" in self.current_mood:
            if not messagebox.askyesno("Warning", "Kamu sedang stres. Yakin tambah tugas?"): return
        
        task = TaskItem(judul, tgl, jam)
        self.tasks.append(task)
        self.refresh_treeview_status()
        
        self.history_stack.append(f"[TAMBAH] {judul}")
        self.update_history()
        self.entry_task.delete(0, "end")
        
        self.save_data()
        
        messagebox.showinfo("Sukses", "Tugas tersimpan")

    def process_mood(self, mood):
        self.current_mood = mood
        self.update_mood_ui()
        self.history_stack.append(f"[MOOD] {mood}")
        self.update_history()
        self.save_data()

    def delete_task(self):
        if not self.tree.selection(): return
        item = self.tree.item(self.tree.selection())
        judul = item['values'][2]
        
        self.tasks = [t for t in self.tasks if t.get_judul() != judul]
        self.refresh_treeview_status()
        self.history_stack.append(f"[HAPUS] {judul}")
        self.update_history()
        self.save_data()

    def refresh_treeview_status(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for t in self.tasks:
            self.tree.insert("", "end", values=t.get_row_data())

    def update_history(self):
        self.log_box.config(state="normal")
        self.log_box.delete("1.0", "end")
        for log in reversed(self.history_stack):
            self.log_box.insert("end", f"• {log}\n")
        self.log_box.config(state="disabled")

    def pop_stack(self):
        if self.history_stack:
            removed = self.history_stack.pop()
            self.update_history()
            self.save_data()
            messagebox.showinfo("Undo", f"Membatalkan: {removed}")

    def clear_all_history(self):
        if not self.history_stack: return
        if messagebox.askyesno("Hapus Semua", "Yakin hapus semua riwayat?"):
            self.history_stack.clear()
            self.update_history()
            self.save_data()
            messagebox.showinfo("Sukses", "Riwayat berhasil dikosongkan.")

    def check_alarm(self):
        now = datetime.datetime.now()
        now_date = now.strftime("%Y-%m-%d")
        now_time = now.strftime("%H:%M")
        
        data_changed = False
        for task in self.tasks:
            if task.get_status() == "Pending":
                if task.get_tgl() == now_date and task.get_jam() == now_time:
                    self.trigger_alarm(task.get_judul())
                    task.set_status("Done") 
                    data_changed = True
        
        if data_changed:
            self.refresh_treeview_status()
            self.save_data()

        self.root.after(1000, self.check_alarm)

    def trigger_alarm(self, judul):
        try:
            self.root.deiconify()
            if self.tray_icon: self.tray_icon.stop()
        except: pass
        self.root.lift()
        
        try:
            if self.custom_sound_path and os.path.exists(self.custom_sound_path) and PYGAME_AVAILABLE:
                pygame.mixer.music.load(self.custom_sound_path)
                pygame.mixer.music.play(loops=-1)
            elif winsound:
                winsound.PlaySound("SystemHand", winsound.SND_ALIAS | winsound.SND_ASYNC | winsound.SND_LOOP)
        except: pass

        msg = f"Saatnya mengerjakan: {judul}"
        if "Stres" in self.current_mood: msg += "\n\nPelan-pelan saja ya."
        ModernAlarmPopup(self.root, "ALARM PENGINGAT", msg, self.stop_sound)

    def stop_sound(self):
        try:
            if PYGAME_AVAILABLE and pygame.mixer.music.get_busy(): pygame.mixer.music.stop()
            if winsound: winsound.PlaySound(None, winsound.SND_PURGE)
        except: pass
        self.root.attributes('-topmost', False)

    def create_tray_icon(self):
        image = Image.new('RGB', (64, 64), (78, 115, 223))
        dc = ImageDraw.Draw(image)
        dc.rectangle((16, 16, 48, 48), fill=(255, 255, 255))
        return image

    def minimize_to_tray(self):
        self.root.withdraw()
        menu = (item('Buka', self.show_window), item('Keluar', self.quit_app))
        self.tray_icon = pystray.Icon("name", self.create_tray_icon(), "Wafly", menu)
        threading.Thread(target=self.tray_icon.run, daemon=True).start()

    def show_window(self):
        self.tray_icon.stop()
        self.root.deiconify()

    def quit_app(self):
        if self.tray_icon: self.tray_icon.stop()
        self.stop_sound()
        self.root.destroy()
        sys.exit()

if __name__ == "__main__":
    root = tk.Tk()
    app = SmartSchedulerApp(root)
    root.mainloop()