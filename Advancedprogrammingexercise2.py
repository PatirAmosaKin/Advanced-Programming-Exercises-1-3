import tkinter as tk
import random

with open("/Users/eithanenaje/Downloads/randomJokes (1).txt", "r", encoding="utf-8") as f:
    jokes = [line.strip().split("?") for line in f if "?" in line]

class JokeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Alexa, Tell Me a Joke")
        self.root.geometry("400x250")
        self.text = tk.Label(root, text="", wraplength=350, font=("Arial", 12), justify="center")
        self.text.pack(expand=True)
        self.button = tk.Button(root, text="Tell me a joke", command=self.show_punchline)
        self.button.pack(pady=5)
        tk.Button(root, text="Quit", command=root.quit).pack()  
        self.new_joke()

    def new_joke(self):
        self.joke = random.choice(jokes)
        self.text.config(text=self.joke[0] + "?")
        self.button.config(text="Show punchline", command=self.show_punchline)

    def show_punchline(self):
        self.text.config(text=f"{self.joke[0]}?\n\n{self.joke[1]}")
        self.button.config(text="Next joke", command=self.new_joke)

root = tk.Tk()
JokeApp(root)
root.mainloop()
