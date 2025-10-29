import tkinter as tk
from tkinter import ttk, messagebox
import statistics


def load_data(filename="/Users/eithanenaje/Downloads/studentMarks.txt"):
    with open(filename, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()[1:]]  # skip count
    students = []
    for line in lines:
        code, name, m1, m2, m3, exam = line.split(",")
        m1, m2, m3, exam = map(int, (m1, m2, m3, exam))
        total_course = m1 + m2 + m3
        total = total_course + exam
        percent = total / 160 * 100
        grade = grade_calc(percent)
        students.append({
            "code": code, "name": name, "course": total_course,
            "exam": exam, "percent": percent, "grade": grade
        })
    return students

def grade_calc(p):
    if p >= 70: return "A"
    elif p >= 60: return "B"
    elif p >= 50: return "C"
    elif p >= 40: return "D"
    return "F"


class StudentManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Manager")
        self.root.geometry("600x400")
        self.root.config(bg="#edf2f4")
        self.data = load_data()
        self.build_ui()

    def build_ui(self):
        title = tk.Label(self.root, text="Student Manager",
                         font=("Arial", 18, "bold"), bg="#edf2f4")
        title.pack(pady=10)

        # Buttons row
        btn_frame = tk.Frame(self.root, bg="#edf2f4")
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="View All Student Records",
                  command=self.view_all, width=22).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Show Highest Score",
                  command=self.show_highest, width=18).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Show Lowest Score",
                  command=self.show_lowest, width=18).grid(row=0, column=2, padx=5)

        # Combobox area
        combo_frame = tk.Frame(self.root, bg="#edf2f4")
        combo_frame.pack(pady=10)
        tk.Label(combo_frame, text="View Individual Student Record:",
                 bg="#edf2f4", font=("Arial", 11)).grid(row=0, column=0, padx=5)
        self.combo = ttk.Combobox(combo_frame, values=[s["name"] for s in self.data], width=25)
        self.combo.grid(row=0, column=1, padx=5)
        tk.Button(combo_frame, text="View Record", command=self.view_one).grid(row=0, column=2, padx=5)

        # Text output area
        self.output = tk.Text(self.root, height=12, width=70, wrap="word")
        self.output.pack(padx=10, pady=5)


    def display(self, text):
        self.output.delete("1.0", "end")
        self.output.insert("end", text)

    def view_all(self):
        lines = []
        for s in self.data:
            lines.append(f"Name: {s['name']}\nNo: {s['code']}\n"
                         f"Coursework: {s['course']}/60 | Exam: {s['exam']}/100\n"
                         f"Overall: {s['percent']:.1f}%  Grade: {s['grade']}\n")
        avg = statistics.mean([s['percent'] for s in self.data])
        lines.append(f"\nTotal Students: {len(self.data)}")
        lines.append(f"Average Percentage: {avg:.1f}%")
        self.display("\n".join(lines))

    def view_one(self):
        name = self.combo.get().strip()
        student = next((s for s in self.data if s["name"] == name), None)
        if not student:
            messagebox.showerror("Error", "Please select a valid student.")
            return
        text = (f"Name: {student['name']}\nNo: {student['code']}\n"
                f"Coursework: {student['course']}/60\nExam: {student['exam']}/100\n"
                f"Overall: {student['percent']:.1f}%\nGrade: {student['grade']}")
        self.display(text)

    def show_highest(self):
        top = max(self.data, key=lambda x: x['percent'])
        self.display(f"Highest Scorer \n\nName: {top['name']}\nNo: {top['code']}\n"
                     f"Coursework: {top['course']}/60\nExam: {top['exam']}/100\n"
                     f"Overall: {top['percent']:.1f}%\nGrade: {top['grade']}")

    def show_lowest(self):
        low = min(self.data, key=lambda x: x['percent'])
        self.display(f"Lowest Scorer \n\nName: {low['name']}\nNo: {low['code']}\n"
                     f"Coursework: {low['course']}/60\nExam: {low['exam']}/100\n"
                     f"Overall: {low['percent']:.1f}%\nGrade: {low['grade']}")


if __name__ == "__main__":
    root = tk.Tk()
    StudentManager(root)
    root.mainloop()
