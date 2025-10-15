from tkinter import *
from PIL import Image, ImageTk, ImageDraw
import time, random

# ===== Helper: Rounded corner images =====
def rounded_image(img_path, size=(220, 220), radius=40):
    img = Image.open(img_path).resize(size, Image.Resampling.LANCZOS).convert("RGBA")
    circle = Image.new('L', size, 0)
    draw = ImageDraw.Draw(circle)
    draw.rounded_rectangle((0, 0, *size), radius=radius, fill=255)
    img.putalpha(circle)
    return ImageTk.PhotoImage(img)

# ===== Boot-up Screen =====
def boot_up_screen():
    boot = Tk()
    boot.geometry("700x400+400+200")
    boot.config(bg="black")
    boot.overrideredirect(True)
    lbl = Label(boot, text="AI SYSTEM INITIALIZING...", font=("Consolas", 22, "bold"), fg="#00FFFF", bg="black")
    lbl.pack(pady=80)
    steps = [
        "🔹 Loading Neural Modules...",
        "🔹 Calibrating Camera Interface...",
        "🔹 Loading Face Database...",
        "🔹 Activating Recognition Core...",
        "✅ System Online. Welcome Shaik Mastan."
    ]
    for step in steps:
        lbl2 = Label(boot, text=step, font=("Consolas", 14), fg="white", bg="black")
        lbl2.pack()
        boot.update()
        time.sleep(0.7)
    boot.destroy()

# ===== Main System Class =====
class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x830+0+0")
        self.root.title("Face Recognition Attendance System")
        self.root.configure(bg="#0B0C10")

        # ===== Canvas for Dynamic Background =====
        self.bg_canvas = Canvas(self.root, width=1530, height=830, highlightthickness=0)
        self.bg_canvas.pack(fill=BOTH, expand=True)
        self.gradient_step = 0
        self.animate_background()

        # ===== Top Header =====
        self.header_frame = Canvas(self.bg_canvas, width=1530, height=150, highlightthickness=0, bg="black")
        self.header_frame.place(x=0, y=0)
        for i in range(1530):
            color = "#%02x%02x%02x" % (11, int(12 + i/10), 160)
            self.header_frame.create_line(i, 0, i, 150, fill=color)

        # ===== Animated Title =====
        self.title_text = self.header_frame.create_text(765, 80,
            text="FACE RECOGNITION ATTENDANCE SYSTEM",
            fill="white", font=("Arial Rounded MT Bold", 35, "bold"))
        self.color_shift()

        # ===== Clock + Status =====
        self.clock_label = Label(self.header_frame, text="", font=("Consolas", 16, "bold"),
                                 bg="#0B0C10", fg="white")
        self.clock_label.place(x=1230, y=10)
        self.quote_label = Label(self.header_frame,
            text="“Artificial Intelligence is the future of accuracy.”",
            font=("Segoe UI", 12, "italic"), bg="#0B0C10", fg="#C5C6C7")
        self.quote_label.place(x=950, y=120)
        self.update_clock()

        # ===== Floating Banner =====
        self.banner_text = Label(self.bg_canvas, text="AI CONTROL DASHBOARD ACTIVE",
                                 font=("Consolas", 14, "bold"), fg="#66FCF1", bg="#0B0C10")
        self.banner_text.place(x=50, y=160)
        self.fade_banner_color()

        # ===== Dynamic Particles =====
        self.particles = []
        for _ in range(30):
            x, y = random.randint(0, 1500), random.randint(200, 800)
            r = random.randint(2, 4)
            self.particles.append([x, y, r])
        self.animate_particles()

        # ===== Feature Buttons =====
        self.feature_imgs = []  # Keep references to prevent garbage collection
        features = [
            ("STUDENT DETAILS", "student_img.jpg"),
            ("FACE DETECTION", "detection_img2.webp"),
            ("ATTENDANCE", "attenimg.jpg"),
            ("HELP DESK", "help.webp"),
            ("TRAIN DATA", "train.webp"),
            ("PHOTOS", "photo.webp"),
            ("DEVELOPER", "developer.jpg"),
            ("EXIT", "exit.webp")
        ]
        x_positions = [180, 480, 780, 1080]
        y_positions = [200, 500]
        i = 0
        for y in y_positions:
            for x in x_positions:
                name, img_name = features[i]
                img_path = rf"C:\Users\masta\OneDrive\Desktop\Projects\FACE_RECOGNIZATION\Images\{img_name}"
                photo = rounded_image(img_path)
                self.feature_imgs.append(photo)  # keep reference

                btn = Label(self.bg_canvas, image=photo, cursor="hand2", bg="#1F2833")
                btn.place(x=x, y=y, width=220, height=220)

                b1 = Button(self.bg_canvas, text=name, font=("Arial", 14, "bold"),
                            bg="#45A29E", fg="white", activebackground="#66FCF1",
                            activeforeground="black", cursor="hand2", relief="flat")
                b1.place(x=x, y=y+230, width=220, height=45)

                # Hover Glow and Zoom with proper late binding
                def on_enter(e, b=b1, l=btn, img_path=img_path, x_pos=x, y_pos=y):
                    b.config(bg="#66FCF1", fg="black", highlightbackground="#00FFFF", highlightthickness=3)
                    hover_photo = rounded_image(img_path, size=(230, 230))
                    l.config(image=hover_photo)
                    l.image = hover_photo
                    l.place_configure(x=x_pos-5, y=y_pos-5, width=230, height=230)

                def on_leave(e, b=b1, l=btn, img_path=img_path, x_pos=x, y_pos=y):
                    b.config(bg="#45A29E", fg="white", highlightthickness=0)
                    normal_photo = rounded_image(img_path, size=(220, 220))
                    l.config(image=normal_photo)
                    l.image = normal_photo
                    l.place_configure(x=x_pos, y=y_pos, width=220, height=220)

                b1.bind("<Enter>", on_enter)
                b1.bind("<Leave>", on_leave)

                i += 1


        # ===== Footer =====
        footer = Label(self.bg_canvas,
            text="Developed by Shaik Mastan | AI & Web Developer",
            font=("Consolas", 14, "bold"), bg="#0B0C10", fg="#C5C6C7")
        footer.place(x=500, y=790)

    # ===== Clock =====
    def update_clock(self):
        current_time = time.strftime("%I:%M:%S %p")
        self.clock_label.config(text=current_time)
        self.root.after(1000, self.update_clock)

    # ===== Glowing Title =====
    def color_shift(self):
        colors = ["#45A29E", "#66FCF1", "#00FFFF", "#1BFFFF"]
        self.header_frame.itemconfig(self.title_text, fill=random.choice(colors))
        self.root.after(500, self.color_shift)

    # ===== Fading Banner =====
    def fade_banner_color(self):
        colors = ["#66FCF1", "#45A29E", "#00FFFF", "#C5C6C7"]
        self.banner_text.config(fg=random.choice(colors))
        self.root.after(600, self.fade_banner_color)

    # ===== Particle Animation =====
    def animate_particles(self):
        self.bg_canvas.delete("particle")
        for p in self.particles:
            x, y, r = p
            self.bg_canvas.create_oval(x, y, x+r, y+r, fill="#00FFFF", outline="", tag="particle")
            p[0] = (x + random.randint(-3, 3)) % 1530
            p[1] = (y + random.randint(-2, 2)) % 830
        self.root.after(60, self.animate_particles)

    # ===== Background Gradient =====
    def animate_background(self):
        colors = ["#0B0C10", "#0C1A20", "#10202A", "#0B0C10"]
        self.bg_canvas.configure(bg=colors[self.gradient_step % len(colors)])
        self.gradient_step += 1
        self.root.after(1000, self.animate_background)

# ===== Main =====
if __name__ == "__main__":
    boot_up_screen()
    root = Tk()
    app = Face_Recognition_System(root)
    root.mainloop()
