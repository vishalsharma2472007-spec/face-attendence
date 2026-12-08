import customtkinter as ctk

#BASIC SETTINGS

ctk.set_appearance_mode("dark")
app = ctk.CTk()
app.title("Registration")
app.geometry("1280x720")

# Colors 

LEFT_BG = "#1e2a7a"
RIGHT_BG = "#0d1220"
CARD_BG = "#161e33"
FIELD_BG = "#1d2742"
FIELD_BORDER = "#2a3558"
TEXT_GREY = "#8f9ab8"
BLUE = "#5b7bff"
GREEN = "#22c55e"

#LEFT PANEL

left = ctk.CTkFrame(app, width=640, corner_radius=0, fg_color=LEFT_BG)
left.pack(side="left", fill="y")
left.pack_propagate(False)   # keeps the frame size fixed

# ---------- Logo + college name ----------
header = ctk.CTkFrame(left, fg_color="transparent")
header.place(x=40, y=30)

logo_box = ctk.CTkFrame(header, width=42, height=42, corner_radius=10, fg_color="white")
logo_box.pack(side="left")
logo_box.pack_propagate(False)

logo_icon = ctk.CTkFrame(logo_box, width=24, height=16, corner_radius=4,
                         fg_color="white", border_width=2, border_color="#2a3a9c")
logo_icon.place(relx=0.5, rely=0.5, anchor="center")

logo_line = ctk.CTkFrame(logo_icon, width=2, height=16, corner_radius=0, fg_color="#2a3a9c")
logo_line.place(relx=0.5, rely=0.5, anchor="center")

name_frame = ctk.CTkFrame(header, fg_color="transparent")
name_frame.pack(side="left", padx=(12, 0))
ctk.CTkLabel(name_frame, text="Mahamaya Polytechnic",
             font=ctk.CTkFont(size=17, weight="bold"), text_color="white").pack(anchor="w")
ctk.CTkLabel(name_frame, text="of Information Technology",
             font=ctk.CTkFont(size=12), text_color="#b8c0ff").pack(anchor="w")

# ---------- Face picture (drawn on a Canvas) ----------
canvas = ctk.CTkCanvas(left, width=220, height=220, bg=LEFT_BG, highlightthickness=0)
canvas.pack(pady=(100, 0))

# 4 scan corners
corner_color = "#a9b6ff"
canvas.create_line(2, 30, 2, 2, 30, 2, fill=corner_color, width=4)
canvas.create_line(190, 2, 218, 2, 218, 30, fill=corner_color, width=4)
canvas.create_line(2, 190, 2, 218, 30, 218, fill=corner_color, width=4)
canvas.create_line(190, 218, 218, 218, 218, 190, fill=corner_color, width=4)

canvas.create_oval(18, 18, 202, 202, fill="#222f7a", outline="#4a5bd0")        # round background
canvas.create_arc(45, 165, 175, 245, start=0, extent=180, fill="#5a6fc4", outline="")   # shirt
canvas.create_rectangle(98, 120, 122, 165, fill="#c49a7a", outline="")         # neck
canvas.create_oval(78, 62, 142, 140, fill="#deb896", outline="")               # face
canvas.create_arc(76, 56, 144, 112, start=0, extent=180, fill="#2a2220", outline="")   # hair
canvas.create_oval(95, 92, 101, 98, fill="#222222", outline="")                # left eye
canvas.create_oval(119, 92, 125, 98, fill="#222222", outline="")               # right eye
canvas.create_arc(100, 100, 120, 118, start=200, extent=140,
                  style="arc", outline="#a05a3c", width=2)                     # smile

# ---------- Title + subtitle ----------
ctk.CTkLabel(left, text="Smart Face Attendance",
             font=ctk.CTkFont(size=32, weight="bold"), text_color="white").pack(pady=(25, 5))
ctk.CTkLabel(left, text="Automated, contactless attendance system for colleges",
             font=ctk.CTkFont(size=13), text_color="#c4cbff").pack()

# ---------- Features list ----------
features_frame = ctk.CTkFrame(left, fg_color="transparent")
features_frame.pack(pady=30)

features = [
    "Only authorised staff can register",
    "Secure and contactless attendance",
    "Strong password policy",
    "Activity log for every login",
]

for text in features:
    row = ctk.CTkFrame(features_frame, fg_color="transparent")
    row.pack(anchor="w", pady=6)
    ctk.CTkLabel(row, text="✓", width=24, height=24, corner_radius=12,
                 fg_color="#2a6a8a", text_color=GREEN,
                 font=ctk.CTkFont(size=12, weight="bold")).pack(side="left")
    ctk.CTkLabel(row, text=text, font=ctk.CTkFont(size=14),
                 text_color="#e3e7ff").pack(side="left", padx=12)

# ---------- Copyright ----------
ctk.CTkLabel(left, text="© 2026 Mahamaya Polytechnic of Information Technology",
             font=ctk.CTkFont(size=11), text_color="#8d98d8").pack(side="bottom", pady=25)


# =====================================================
# 3. RIGHT PANEL (form side) - all using GRID
# =====================================================
right = ctk.CTkFrame(app, corner_radius=0, fg_color=RIGHT_BG)
right.pack(side="left", fill="both", expand=True)


# This makes the card sit exactly in the center of the right panel
right.grid_rowconfigure(0, weight=1)
right.grid_columnconfigure(0, weight=1)

# The card has NO fixed height, so it grows to fit everything
# (this is why the button and login link will not disappear now)
card = ctk.CTkFrame(right, corner_radius=22, fg_color=CARD_BG)
card.grid(row=0, column=0, padx=40, pady=20)
card.grid_columnconfigure((0, 1), weight=1, uniform="cols")   # 2 equal columns

FIELD_WIDTH = 240   # width of every input box


# ---------- Helper functions ----------
def make_label(text, row, col, colspan=1):
    """Small label above a field"""
    ctk.CTkLabel(card, text=text, font=ctk.CTkFont(size=12, weight="bold"),
                 text_color=TEXT_GREY).grid(row=row, column=col, columnspan=colspan,
                                            sticky="w", padx=20, pady=(8, 0))


def make_entry(row, col, colspan=1):
    """Empty text box"""
    entry = ctk.CTkEntry(card, width=FIELD_WIDTH, height=44, corner_radius=10,
                         fg_color=FIELD_BG, border_color=FIELD_BORDER, text_color="white")
    entry.grid(row=row, column=col, columnspan=colspan, sticky="ew", padx=20, pady=(4, 0))
    return entry


def make_dropdown(values, default_text, row, col):
    """Dropdown (select box) with a default message"""
    menu = ctk.CTkOptionMenu(card, values=values, width=FIELD_WIDTH, height=44,
                             corner_radius=10, fg_color=FIELD_BG,
                             button_color=FIELD_BG, button_hover_color=FIELD_BORDER,
                             text_color="white")
    menu.set(default_text)
    menu.grid(row=row, column=col, sticky="ew", padx=20, pady=(4, 0))
    return menu


def toggle_password(entry):
    if entry.cget("show") == "•":
        entry.configure(show="")
    else:
        entry.configure(show="•")


def make_password(row, col):
    """Password box with an eye button"""
    box = ctk.CTkFrame(card, width=FIELD_WIDTH, height=44, corner_radius=10,
                       fg_color=FIELD_BG, border_width=2, border_color=FIELD_BORDER)
    box.grid(row=row, column=col, sticky="ew", padx=20, pady=(4, 0))
    box.pack_propagate(False)

    entry = ctk.CTkEntry(box, show="•", fg_color="transparent", border_width=0,
                         text_color="white")
    entry.pack(side="left", fill="both", expand=True, padx=(5, 0))

    eye = ctk.CTkButton(box, text="👁", width=30, fg_color="transparent",
                        hover_color=FIELD_BORDER, text_color=TEXT_GREY,
                        command=lambda: toggle_password(entry))
    eye.pack(side="right", padx=5)
    return entry


# ---------- Title (row 0 and 1) ----------
ctk.CTkLabel(card, text="Registration", font=ctk.CTkFont(size=28, weight="bold"),
             text_color="white").grid(row=0, column=0, columnspan=2, sticky="w",
                                      padx=20, pady=(25, 0))
ctk.CTkLabel(card, text="Create a new account for the college",
             font=ctk.CTkFont(size=13), text_color=TEXT_GREY).grid(
    row=1, column=0, columnspan=2, sticky="w", padx=20, pady=(0, 5))

# ---------- Row 2-3: Full Name + Mobile Number ----------
make_label("Full Name", 2, 0)
make_label("Mobile Number", 2, 1)
name_entry = make_entry(3, 0)
mobile_entry = make_entry(3, 1)

# ---------- Row 4-5: Email (full width) ----------
make_label("Email", 4, 0, colspan=2)
email_entry = make_entry(5, 0, colspan=2)

# ---------- Row 6-7: Designation + Department ----------
make_label("Designation", 6, 0)
make_label("Department", 6, 1)
designation_menu = make_dropdown(["Principal / HOD", "Professor", "Administrator"],
                                 "Select Designation", 7, 0)
dept_menu = make_dropdown(["Computer Science", "Information Technology", "Electronics"],
                          "Select Department", 7, 1)

# ---------- Row 8-9: Password + Confirm Password ----------
make_label("Password", 8, 0)
make_label("Confirm Password", 8, 1)
password_entry = make_password(9, 0)
confirm_entry = make_password(9, 1)

# ---------- Row 10: Password strength bars ----------
strength_frame = ctk.CTkFrame(card, fg_color="transparent")
strength_frame.grid(row=10, column=0, columnspan=2, sticky="ew", padx=20, pady=(18, 0))
strength_frame.grid_columnconfigure((0, 1, 2, 3), weight=1, uniform="bars")

bars = []   # we keep the 4 bars in a list so we can change their color later
for i in range(4):
    bar = ctk.CTkFrame(strength_frame, height=6, corner_radius=3, fg_color=FIELD_BG)
    bar.grid(row=0, column=i, sticky="ew", padx=3)
    bars.append(bar)

# ---------- Row 11: Strength text ----------
strength_text = ctk.CTkFrame(card, fg_color="transparent")
strength_text.grid(row=11, column=0, columnspan=2, sticky="w", padx=20, pady=(8, 0))
ctk.CTkLabel(strength_text, text="Password strength:", font=ctk.CTkFont(size=12),
             text_color=TEXT_GREY).pack(side="left")
strength_label = ctk.CTkLabel(strength_text, text="", font=ctk.CTkFont(size=12, weight="bold"))
strength_label.pack(side="left", padx=4)


def check_strength(event=None):
    """Runs every time a key is typed in the password box"""
    pwd = password_entry.get()
    score = 0
    if len(pwd) >= 8:
        score += 1                                   # at least 8 characters
    if any(ch.isdigit() for ch in pwd):
        score += 1                                   # has a number
    if any(ch.isupper() for ch in pwd):
        score += 1                                   # has a capital letter
    if any(not ch.isalnum() for ch in pwd):
        score += 1                                   # has a special character

    if pwd == "":
        score = 0

    names = ["", "Weak", "Fair", "Good", "Strong"]
    colors = [TEXT_GREY, "#ef4444", "#f59e0b", "#84cc16", GREEN]

    # color the bars: the first "score" bars get the color, the rest stay dark
    for i in range(4):
        if i < score:
            bars[i].configure(fg_color=colors[score])
        else:
            bars[i].configure(fg_color=FIELD_BG)

    strength_label.configure(text=names[score], text_color=colors[score])


password_entry.bind("<KeyRelease>", check_strength)

# ---------- Row 12: Terms checkbox ----------
terms_check = ctk.CTkCheckBox(card, text="I agree to the college Terms & Privacy Policy",
                              font=ctk.CTkFont(size=12), text_color="#c4cbe0",
                              fg_color=BLUE, hover_color=BLUE,
                              checkbox_width=20, checkbox_height=20)
terms_check.grid(row=12, column=0, columnspan=2, sticky="w", padx=20, pady=(18, 0))


# ---------- Button click ----------
def register():
    print("Name:", name_entry.get())
    print("Mobile:", mobile_entry.get())
    print("Email:", email_entry.get())
    print("Designation:", designation_menu.get())
    print("Department:", dept_menu.get())
    print("Terms accepted:", terms_check.get())   # 1 = ticked, 0 = not ticked


# ---------- Row 13: Register button ----------
register_btn = ctk.CTkButton(card, text="Register", height=44, corner_radius=10,
                             fg_color=BLUE, hover_color="#4a68e0",
                             font=ctk.CTkFont(size=15, weight="bold"),
                             command=register)
register_btn.grid(row=13, column=0, columnspan=2, sticky="ew", padx=20, pady=(18, 0))

# ---------- Row 14: Login link ----------
login_frame = ctk.CTkFrame(card, fg_color="transparent")
login_frame.grid(row=14, column=0, columnspan=2, pady=(16, 22))
ctk.CTkLabel(login_frame, text="Already have an account?", font=ctk.CTkFont(size=13),
             text_color=TEXT_GREY).pack(side="left")
ctk.CTkLabel(login_frame, text="Login", font=ctk.CTkFont(size=13, weight="bold"),
             text_color=BLUE, cursor="hand2").pack(side="left", padx=6)


# =====================================================
# 4. RUN THE WINDOW
# =====================================================
app.mainloop()
