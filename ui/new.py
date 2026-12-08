import re
import customtkinter as ctk

# ---------- Colors aur font ----------
BG = "#0b111d"        # right panel ka background
CARD = "#172033"      # card ka color
FIELD = "#1d2740"     # input / tab ka background
LINE = "#2a3552"      # stepper ki line
TEXT = "#f3f6fc"
MUTED = "#8c97b2"
ACCENT = "#5b7cff"    # blue
GREEN = "#22c55e"
RED = "#ff7a8a"
FONT = "Segoe UI"

ctk.set_appearance_mode("dark")

# ---------- Window ----------
root = ctk.CTk()
root.title("Forgot Password")
root.geometry("640x720")
root.configure(fg_color=BG)
root.grid_columnconfigure(0, weight=1)   # card ko beech me rakhne ke liye
root.grid_rowconfigure(0, weight=1)

# ---------- Card ----------
card = ctk.CTkFrame(root, corner_radius=24, fg_color=CARD)
card.grid(row=0, column=0, sticky="n", padx=24, pady=(40, 24))   # sticky="n" = hamesha upar se fixed
card.grid_columnconfigure(0, weight=1)

# ---------- Stepper (progress bar) : card ki row 0 ----------
bar = ctk.CTkFrame(card, fg_color="transparent", width=380, height=64)
bar.grid(row=0, column=0, padx=40, pady=(36, 0), sticky="ew")
bar.grid_propagate(False)                 # bar ki size fixed rahe
bar.grid_columnconfigure((1, 3), weight=1)  # col 1 aur 3 (lines) failengi

active = 3                               # 1 = Verify, 2 = Reset, 3 = Done
names = ["Verify", "Reset", "Done"]
for i in range(3):
    n = i + 1
    if n < active:                        # complete step -> green tick
        bg, txt, name_color, weight = GREEN, "✓", MUTED, "normal"
    elif n == active:                     # current step -> blue
        bg, txt, name_color, weight = ACCENT, str(n), TEXT, "bold"
    else:                                 # baki steps -> dark
        bg, txt, name_color, weight = FIELD, str(n), MUTED, "normal"

    # gol number wala circle (row 0)
    ctk.CTkLabel(bar, text=txt, width=30, height=30, corner_radius=15,
                 fg_color=bg, text_color="white",
                 font=(FONT, 14, "bold")).grid(row=0, column=i * 2)
    # circle ke neeche naam (row 1)
    ctk.CTkLabel(bar, text=names[i], text_color=name_color,
                 font=(FONT, 12, weight)).grid(row=1, column=i * 2, pady=(6, 0))
    # do circles ke beech line
    if i < 2:
        ctk.CTkFrame(bar, height=2, corner_radius=0,
                     fg_color=GREEN if n < active else LINE
                     ).grid(row=0, column=i * 2 + 1, sticky="ew")

# ---------- Body: card ki row 1 ----------
body = ctk.CTkFrame(card, fg_color="transparent", width=380)
body.grid(row=1, column=0, padx=40, pady=(24, 36))
body.grid_columnconfigure(0, weight=1)

# Key icon wala gol circle
ctk.CTkLabel(body, text="🔑", width=64, height=64, corner_radius=32,
             fg_color="#26335a", font=(FONT, 26)).grid(row=0, column=0, pady=(0, 14))

# Title
ctk.CTkLabel(body, text="Forgot Password?", text_color=TEXT,
             font=(FONT, 26, "bold")).grid(row=1, column=0)

# Subtitle (2 line)
ctk.CTkLabel(body, text="Apna registered email ya mobile number daalein.\n"
                        "Hum aapko password reset ka OTP bhejenge.",
             text_color=MUTED, font=(FONT, 13), justify="center"
             ).grid(row=2, column=0, pady=(8, 20))

# ---------- Email / Mobile switch ----------
mode = {"v": "Email"}                          # abhi kaunsa tab selected hai
value = ctk.StringVar(value="admin@greenfield.edu")   # entry ki value

# Input ka label (tab badalne par text badlega)
label = ctk.CTkLabel(body, text="Registered Email", text_color=MUTED,
                     anchor="w", font=(FONT, 13, "bold"))
label.grid(row=4, column=0, sticky="w", pady=(16, 6))

# Input box
entry = ctk.CTkEntry(body, textvariable=value, height=46, corner_radius=12,
                     border_width=0, fg_color=FIELD, text_color=TEXT,
                     font=(FONT, 14))
entry.grid(row=5, column=0, sticky="ew")

# Error message yahan dikhega
error = ctk.CTkLabel(body, text="", text_color=RED, font=(FONT, 12))
error.grid(row=6, column=0, pady=(8, 0))


def change_mode(choice):
    """Email / Mobile tab dabane par label aur input badalta hai"""
    mode["v"] = choice
    error.configure(text="")
    if choice == "Email":
        label.configure(text="Registered Email")
        entry.configure(placeholder_text="")
        value.set("admin@greenfield.edu")
    else:
        label.configure(text="Registered Mobile Number")
        entry.configure(placeholder_text="10 digit mobile number")
        value.set("")


# Tab buttons (Email | Mobile)
ctk.CTkSegmentedButton(body, values=["Email", "Mobile"], command=change_mode,
                       height=38, corner_radius=12, fg_color=FIELD,
                       selected_color=ACCENT, selected_hover_color=ACCENT,
                       unselected_color=FIELD, unselected_hover_color=LINE,
                       text_color=TEXT, font=(FONT, 14, "bold")
                       ).grid(row=3, column=0, sticky="ew",col)


def send_otp():
    """Send OTP dabane par input check karta hai"""
    v = value.get().strip()
    if mode["v"] == "Email":
        ok = re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", v)      # email format
        msg = "Sahi email address daalein."
    else:
        ok = re.match(r"^[6-9]\d{9}$", v)                    # 10 digit mobile
        msg = "Sahi 10 digit mobile number daalein."

    if not ok:
        error.configure(text=msg)
        return
    # TODO: yahan backend se OTP bhejne ki API call lagayein
    print("OTP bhejna hai:", mode["v"], v)


# Send OTP button
ctk.CTkButton(body, text="Send OTP", height=46, corner_radius=10,
              fg_color=ACCENT, hover_color="#4a68e6",
              font=(FONT, 16, "bold"), command=send_otp
              ).grid(row=7, column=0, sticky="ew", pady=(8, 0))

# Back to Login (link jaisa button)
ctk.CTkButton(body, text="‹  Back to Login", fg_color="transparent", hover=False,
              text_color=ACCENT, font=(FONT, 13, "bold"),
              command=lambda: print("Back to Login")
              ).grid(row=8, column=0, pady=(20, 0))

root.mainloop()