import math
import time
from datetime import datetime
import tkinter as tk


class ClockApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("时钟界面")
        self.root.geometry("420x520")
        self.root.resizable(False, False)

        self.canvas_size = 400
        self.canvas = tk.Canvas(root, width=self.canvas_size, height=self.canvas_size, bg="#ffffff")
        self.canvas.pack(pady=10)

        self.digital_label = tk.Label(root, text="", font=("Helvetica", 24, "bold"), fg="#333333")
        self.digital_label.pack(pady=8)

        self.date_label = tk.Label(root, text="", font=("Helvetica", 14), fg="#666666")
        self.date_label.pack()

        self.center = self.canvas_size // 2
        self.radius = self.canvas_size // 2 - 30
        self.draw_clock_face()
        self.update_clock()

    def draw_clock_face(self) -> None:
        self.canvas.create_oval(
            self.center - self.radius,
            self.center - self.radius,
            self.center + self.radius,
            self.center + self.radius,
            outline="#333333",
            width=4,
            fill="#f4f4f4",
        )

        for hour in range(1, 13):
            angle = math.radians((hour - 3) * 30)
            x = self.center + (self.radius - 35) * math.cos(angle)
            y = self.center + (self.radius - 35) * math.sin(angle)
            self.canvas.create_text(x, y, text=str(hour), font=("Helvetica", 16, "bold"), fill="#222222")

        for tick in range(60):
            angle = math.radians((tick - 15) * 6)
            x1 = self.center + (self.radius - 10) * math.cos(angle)
            y1 = self.center + (self.radius - 10) * math.sin(angle)
            x2 = self.center + self.radius * math.cos(angle)
            y2 = self.center + self.radius * math.sin(angle)
            width = 3 if tick % 5 == 0 else 1
            self.canvas.create_line(x1, y1, x2, y2, fill="#555555", width=width)

    def update_clock(self) -> None:
        now = datetime.now()
        self.canvas.delete("hands")

        self.digital_label.configure(text=now.strftime("%H:%M:%S"))
        self.date_label.configure(text=now.strftime("%Y年%m月%d日 %A"))

        hour = now.hour % 12
        minute = now.minute
        second = now.second
        millisecond = now.microsecond // 1000

        hour_angle = math.radians((hour + minute / 60 + second / 3600 - 3) * 30)
        minute_angle = math.radians((minute + second / 60 - 15) * 6)
        second_angle = math.radians((second + millisecond / 1000 - 15) * 6)

        self.draw_hand(hour_angle, length=self.radius * 0.5, width=6, color="#333333")
        self.draw_hand(minute_angle, length=self.radius * 0.75, width=4, color="#555555")
        self.draw_hand(second_angle, length=self.radius * 0.85, width=2, color="#e74c3c")

        self.canvas.create_oval(
            self.center - 8,
            self.center - 8,
            self.center + 8,
            self.center + 8,
            fill="#333333",
            outline="",
            tags="hands",
        )

        self.root.after(100, self.update_clock)

    def draw_hand(self, angle: float, length: float, width: int, color: str) -> None:
        x = self.center + length * math.cos(angle)
        y = self.center + length * math.sin(angle)
        self.canvas.create_line(
            self.center,
            self.center,
            x,
            y,
            fill=color,
            width=width,
            capstyle=tk.ROUND,
            tags="hands",
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = ClockApp(root)
    root.mainloop()
