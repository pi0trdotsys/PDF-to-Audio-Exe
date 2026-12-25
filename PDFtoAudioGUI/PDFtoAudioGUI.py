import ctypes
import math
import os
import sys
import threading
import time
import tkinter as tk
from tkinter import filedialog, messagebox

# The texts are shared with the console version and lie one folder higher
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from i18n import CHOICES, load_choice, save_choice, set_language, t

# Colors of the program icon
ORANGE = "#ff9a1c"
SHADE = "#d97400"
INK = "#241300"

# Left brace of the NullPointer Studio logo in its 240 x 180 box, for a smooth canvas line
BRACE = [
    (54, 8), (32, 8), (32, 30), (32, 30), (32, 68), (32, 68), (32, 90), (10, 90), (10, 90),
    (32, 90), (32, 112), (32, 112), (32, 150), (32, 150), (32, 172), (54, 172),
]

def load_libraries():
    # These take the longest to load. In the background they do not hold up the window.
    import PyPDF2
    import pyttsx3

def convert_pdf_to_audio():
    # Open file dialog to select a PDF file
    pdf_path = filedialog.askopenfilename(title=t("select_pdf"), filetypes=[(t("pdf_files"), "*.pdf")])
    
    if not pdf_path:  # If no file is selected, return
        return

    # Check if the selected file is a PDF
    if not pdf_path.lower().endswith('.pdf'):
        messagebox.showerror(t("invalid_title"), t("invalid"))
        return

    # Read text from the PDF file
    try:
        # Already loaded by load_libraries(), or this waits until they are
        from PyPDF2 import PdfReader
        import pyttsx3

        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""

        if text.strip():
            # Initialize pyttsx3
            engine = pyttsx3.init()

            # The Windows speech engine writes WAV, whatever the file is called
            wav_output = os.path.splitext(os.path.basename(pdf_path))[0] + ".wav"
            wav_path = os.path.join(os.path.dirname(pdf_path), wav_output)

            # Set voice and speed settings
            engine.setProperty('rate', 200)  # Set speed (default is 200)

            # Convert text to speech
            engine.save_to_file(text, wav_path)
            engine.runAndWait()

            messagebox.showinfo(t("success_title"), t("success", file=wav_output))
        else:
            messagebox.showwarning(t("no_text_title"), t("no_text"))
    except Exception as e:
        messagebox.showerror(t("error_title"), t("error", error=e))

def draw_studio_logo(canvas, x, y, height, color):
    """Draw the NullPointer Studio logo with its name, centered on x and y."""
    k = height / 180
    name = canvas.create_text(0, 0, text="NullPointer Studio", anchor="w", fill=color, font=("Consolas", 10))
    left, _, right, _ = canvas.bbox(name)
    x -= (right - left + 280 * k) / 2
    canvas.coords(name, x + 280 * k, y)

    mirrored = [(240 - u, v) for u, v in BRACE]
    letter = [(68, 153), (68, 33), (172, 153), (172, 33)]
    for points, smooth in ((BRACE, True), (mirrored, True), (letter, False)):
        canvas.create_line([(x + u * k, y + (v - 90) * k) for u, v in points], smooth=smooth,
                           fill=color, width=14 * k, capstyle="round", joinstyle="round")
    canvas.create_oval(x + 162 * k, y + 63 * k, x + 182 * k, y + 83 * k, fill=color, outline="")

def animations_enabled():
    """False when animations are turned off in the Windows settings."""
    enabled = ctypes.c_int(1)
    if sys.platform == "win32":
        ctypes.windll.user32.SystemParametersInfoW(0x1042, 0, ctypes.byref(enabled), 0)  # SPI_GETCLIENTAREAANIMATION
    return bool(enabled.value)

def progress(ms, start, end):
    """Progress from 0 to 1 between two moments, with a soft start and stop."""
    t = min(1.0, max(0.0, (ms - start) / (end - start)))
    return t * t * (3 - 2 * t)

def blend(a, b, t):
    """Color between a and b, because a canvas has no transparency."""
    pairs = ((int(a[i:i + 2], 16), int(b[i:i + 2], 16)) for i in (1, 3, 5))
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in pairs)

class StartScreen(tk.Canvas):
    """Covers the window for 0.9 s: the lines of a page fly out and become a sound wave.

    The program is ready underneath, so nothing waits for it. A click or a key closes it at once.
    """

    DURATION = 900  # ms
    WAVE = [8, 16, 32, 20, 38, 26, 12]  # height of each bar, one for every line of the page

    def __init__(self, root):
        super().__init__(root, bg=ORANGE, highlightthickness=0, bd=0)
        self.root = root
        self.started = None
        self.place(x=0, y=0, relwidth=1, relheight=1)
        self.bind("<Button-1>", self.close)
        root.bind("<Key>", self.close)
        self.job = self.after(1, self.tick)

    def tick(self):
        # Planned before drawing, so an error in draw() cannot leave the window covered
        self.job = self.after(15, self.tick)
        if self.started is None:
            if not self.winfo_viewable():
                return
            self.started = time.perf_counter()
        ms = (time.perf_counter() - self.started) * 1000
        if ms < self.DURATION:
            self.draw(ms)
        else:
            self.close()

    def close(self, event=None):
        self.after_cancel(self.job)
        self.root.unbind("<Key>")
        self.destroy()

    def draw(self, ms):
        self.delete("all")
        width, height = self.winfo_width(), self.winfo_height()
        k = min(width / 300, height / 150)
        x, y = width / 2, height * 0.42

        # The page pops up in the middle and moves aside to make room for the wave
        size = k * (0.6 + 0.4 * progress(ms, 0, 150))
        page = x - 52 * k * progress(ms, 190, 400)
        corners = [(-23, -31), (11, -31), (23, -19), (23, 31), (-23, 31)]
        self.create_polygon([(page + (u + 2.5) * size, y + (v + 2.5) * size) for u, v in corners], fill=SHADE)
        self.create_polygon([(page + u * size, y + v * size) for u, v in corners], fill="#ffffff")
        self.create_polygon([(page + u * size, y + v * size) for u, v in ((11, -31), (11, -19), (23, -19))], fill="#ffd9a6")

        for i, bar in enumerate(self.WAVE):
            line = page - 16 * size, y + (7 * i - 21) * size, page + (16 if 1 < i < 6 else 4) * size
            self.create_line(line[0], line[1], line[2], line[1], fill="#e3ddd6", width=2.5 * size)

            # A line of text turns upright on its way to the wave and then moves like sound.
            # The first one flies the farthest, so they do not cross.
            fly = progress(ms, 210 + 35 * i, 400 + 35 * i)
            half = bar * k * (0.75 + 0.25 * math.sin(ms / 38 + i * 1.7)) * fly / 2
            to = x + (72 - 13 * i) * k
            points = [(line[0], line[1], to, y - half), (line[2], line[1], to, y + half)]
            self.create_line([(a + (c - a) * fly, b + (d - b) * fly) for a, b, c, d in points],
                             fill=INK, width=(2.5 + 4 * fly) * k, capstyle="round")

        draw_studio_logo(self, x, height - 22 * k, 20 * k, blend(ORANGE, INK, progress(ms, 90, 330)))

        # At the end the whole screen slides up and uncovers the window
        self.place_configure(y=-height * progress(ms, 740, self.DURATION))

class LanguageSwitch(tk.Frame):
    """AUTO, PL and EN. A click saves the choice and calls refresh() to show the new texts."""

    def __init__(self, root, refresh):
        super().__init__(root)
        self.refresh = refresh
        self.labels = {}
        for choice in CHOICES:
            label = tk.Label(self, text=choice.upper(), font=("Consolas", 9), cursor="hand2")
            label.bind("<Button-1>", lambda event, choice=choice: self.choose(choice))
            label.pack(side="left", padx=1)
            self.labels[choice] = label
        self.color = label.cget("fg")
        self.show(load_choice())

    def choose(self, choice):
        save_choice(choice)
        self.show(choice)

    def show(self, choice):
        set_language(choice)
        for name, label in self.labels.items():
            label.config(fg=SHADE if name == choice else self.color)
        self.refresh()

def build_window(root):
    root.geometry("300x150")

    # Create a button to start the conversion
    convert_button = tk.Button(root, command=convert_pdf_to_audio)
    convert_button.pack(pady=30)

    # The studio logo at the bottom of the window
    signature = tk.Canvas(root, width=220, height=20, bg=root.cget("bg"), highlightthickness=0)
    draw_studio_logo(signature, 110, 10, 15, "#6b6b6b")
    signature.pack(side="bottom", pady=8)

    def refresh():
        root.title(t("window_title"))
        convert_button.config(text=t("convert"))

    # The language switch in the top right corner
    LanguageSwitch(root, refresh).place(relx=1, x=-4, y=3, anchor="ne")

def main():
    # Create the main window
    root = tk.Tk()
    build_window(root)

    if animations_enabled():
        StartScreen(root)
    threading.Thread(target=load_libraries, daemon=True).start()

    # Start the GUI event loop
    root.mainloop()

if __name__ == "__main__":
    main()
