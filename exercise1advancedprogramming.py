import tkinter as tk
from tkinter import messagebox
import random


def randomInt(level):
    """Return random integer based on difficulty."""
    if level == 1:
        return random.randint(1, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)

def decideOperation():
    """Randomly choose + or -."""
    return random.choice(['+', '-'])

def isCorrect(user_answer, correct_answer):
    """Check if user answer is correct."""
    return user_answer == correct_answer

def grade(score):
    """Return grade based on score."""
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    else:
        return "Try Again"

class ArithmeticQuiz:
    def __init__(self, root):
        self.root = root
        self.root.title("Arithmetic Quiz")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        self.score = 0
        self.question_num = 0
        self.level = 1
        self.attempt = 1

        self.main_frame = tk.Frame(root)
        self.main_frame.pack(expand=True, fill='both')

        self.displayMenu()

    # -------- Menu --------
    def displayMenu(self):
        self.clearFrame()
        tk.Label(self.main_frame, text="DIFFICULTY LEVEL", font=("Arial", 16, "bold")).pack(pady=20)

        tk.Button(self.main_frame, text="1. Easy", width=20, command=lambda: self.startQuiz(1)).pack(pady=5)
        tk.Button(self.main_frame, text="2. Moderate", width=20, command=lambda: self.startQuiz(2)).pack(pady=5)
        tk.Button(self.main_frame, text="3. Advanced", width=20, command=lambda: self.startQuiz(3)).pack(pady=5)

    # -------- Start Quiz --------
    def startQuiz(self, level):
        self.level = level
        self.score = 0
        self.question_num = 0
        self.nextProblem()

    # -------- Display a Problem --------
    def nextProblem(self):
        if self.question_num == 10:
            self.displayResults()
            return

        self.clearFrame()
        self.attempt = 1
        self.num1 = randomInt(self.level)
        self.num2 = randomInt(self.level)
        self.op = decideOperation()

        self.correct_answer = self.num1 + self.num2 if self.op == '+' else self.num1 - self.num2

        self.question_num += 1
        tk.Label(self.main_frame, text=f"Question {self.question_num}/10", font=("Arial", 12)).pack(pady=10)
        tk.Label(self.main_frame, text=f"{self.num1} {self.op} {self.num2} =", font=("Arial", 20, "bold")).pack(pady=10)

        self.answer_entry = tk.Entry(self.main_frame, font=("Arial", 16))
        self.answer_entry.pack()
        self.answer_entry.focus()

        tk.Button(self.main_frame, text="Submit", command=self.checkAnswer).pack(pady=15)

    # -------- Check Answer --------
    def checkAnswer(self):
        try:
            user_answer = int(self.answer_entry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a number.")
            return

        if isCorrect(user_answer, self.correct_answer):
            if self.attempt == 1:
                self.score += 10
                messagebox.showinfo("Correct!", "Great job! +10 points")
            else:
                self.score += 5
                messagebox.showinfo("Correct!", "Nice! +5 points")
            self.nextProblem()
        else:
            if self.attempt == 1:
                self.attempt += 1
                messagebox.showwarning("Incorrect", "Try again!")
            else:
                messagebox.showinfo("Incorrect", f"Wrong again! The correct answer was {self.correct_answer}.")
                self.nextProblem()


    def displayResults(self):
        self.clearFrame()
        tk.Label(self.main_frame, text="QUIZ COMPLETE!", font=("Arial", 18, "bold")).pack(pady=10)
        tk.Label(self.main_frame, text=f"Your final score: {self.score}/100", font=("Arial", 14)).pack(pady=5)
        tk.Label(self.main_frame, text=f"Your Grade: {grade(self.score)}", font=("Arial", 14, "italic")).pack(pady=5)

        tk.Button(self.main_frame, text="Play Again", command=self.displayMenu).pack(pady=10)
        tk.Button(self.main_frame, text="Exit", command=self.root.quit).pack()


    def clearFrame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()



if __name__ == "__main__":
    root = tk.Tk()
    app = ArithmeticQuiz(root)
    root.mainloop()
