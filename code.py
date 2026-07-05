import tkinter as tk
from tkinter import messagebox

# -----------------------
# Cute pastel theme 🎨
# -----------------------
BG = "#fff6fb"
CARD = "#ffe6f2"
BUTTON = "#ff9ecb"
BUTTON_HOVER = "#ff86bf"
TEXT = "#5a3b4d"

FONT_TITLE = ("Comic Sans MS", 18, "bold")
FONT_NORMAL = ("Comic Sans MS", 11)


# -----------------------
# Color palettes
# -----------------------
PALETTES = {
    "Soft Spring": ["#f6c28b", "#ffd27f", "#ffb7a5", "#f7e7b6", "#b6d7a8"],
    "Warm Autumn": ["#c96f3c", "#8a4f2d", "#d68c45", "#6b8e23", "#e0a96d"],
    "Cool Summer": ["#9bb7d4", "#c3b1e1", "#a7c7e7", "#d6cadd", "#7fa7c9"],
    "Deep Winter": ["#2e4057", "#6a0572", "#b80c09", "#1b1b3a", "#3a0ca3"],
    "Light Summer": ["#e6f2ff", "#d8bfd8", "#cde7f0", "#f7d6e0", "#b5d6ff"],
    "Soft Autumn": ["#b08968", "#ddb892", "#a3b18a", "#cb997e", "#7f5539"],
}


# -----------------------
# Cute button
# -----------------------
class CuteButton(tk.Button):
    def __init__(self, parent, **kwargs):
        super().__init__(
            parent,
            bg=BUTTON,
            fg="white",
            relief="flat",
            padx=12,
            pady=6,
            font=FONT_NORMAL,
            cursor="hand2",
            **kwargs
        )
        self.bind("<Enter>", lambda e: self.config(bg=BUTTON_HOVER))
        self.bind("<Leave>", lambda e: self.config(bg=BUTTON))


# -----------------------
# Main app
# -----------------------
class ColorApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Cute Color Palette Finder")
        self.geometry("520x600")
        self.configure(bg=BG)

        self.build_ui()

    # -----------------------
    # UI
    # -----------------------
    def build_ui(self):
        tk.Label(
            self,
            text="Color Vibe Finder",
            bg=BG,
            fg=TEXT,
            font=FONT_TITLE
        ).pack(pady=10)

        card = tk.Frame(self, bg=CARD, padx=20, pady=20)
        card.pack(padx=20, pady=10, fill="x")

        # Undertone
        tk.Label(card, text="1. Your undertone?", bg=CARD, fg=TEXT).pack(anchor="w")
        self.undertone = tk.StringVar(value="Warm")
        for opt in ["Warm", "Cool", "Neutral"]:
            tk.Radiobutton(card, text=opt, variable=self.undertone, value=opt,
                           bg=CARD, fg=TEXT).pack(anchor="w")

        # Contrast
        tk.Label(card, text="\n2. Your contrast level?", bg=CARD, fg=TEXT).pack(anchor="w")
        self.contrast = tk.StringVar(value="Medium")
        for opt in ["Low", "Medium", "High"]:
            tk.Radiobutton(card, text=opt, variable=self.contrast, value=opt,
                           bg=CARD, fg=TEXT).pack(anchor="w")

        # Depth
        tk.Label(card, text="\n3. Your depth?", bg=CARD, fg=TEXT).pack(anchor="w")
        self.depth = tk.StringVar(value="Medium")
        for opt in ["Light", "Medium", "Deep"]:
            tk.Radiobutton(card, text=opt, variable=self.depth, value=opt,
                           bg=CARD, fg=TEXT).pack(anchor="w")

        CuteButton(self, text="Find My Palette 🎀", command=self.calculate).pack(pady=10)

        self.result_label = tk.Label(self, bg=BG, fg=TEXT, font=("Comic Sans MS", 14, "bold"))
        self.result_label.pack(pady=5)

        self.palette_frame = tk.Frame(self, bg=BG)
        self.palette_frame.pack(pady=10)

    # -----------------------
    # Logic
    # -----------------------
    def calculate(self):
        u = self.undertone.get()
        c = self.contrast.get()
        d = self.depth.get()

        # Simple matching logic
        if u == "Warm" and d == "Light":
            season = "Soft Spring"
        elif u == "Warm" and d == "Deep":
            season = "Warm Autumn"
        elif u == "Cool" and d == "Light":
            season = "Light Summer"
        elif u == "Cool" and d == "Deep":
            season = "Deep Winter"
        elif u == "Neutral" and c == "Low":
            season = "Soft Autumn"
        else:
            season = "Cool Summer"

        self.show_palette(season)

    # -----------------------
    # Display palette
    # -----------------------
    def show_palette(self, season):
        for w in self.palette_frame.winfo_children():
            w.destroy()

        self.result_label.config(text=f"You match: {season} ✨")

        colors = PALETTES[season]

        for col in colors:
            box = tk.Frame(
                self.palette_frame,
                bg=col,
                width=60,
                height=60
            )
            box.pack(side="left", padx=6)
            box.pack_propagate(False)


# -----------------------
# Run
# -----------------------
if __name__ == "__main__":
    ColorApp().mainloop()
