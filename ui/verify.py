import customtkinter as ctk
from helper_function import helper
Field_width = 240
LEFT_BG = "#1e2a7a"
RIGHT_BG = "#0d1220"
CARD_BG = "#161e33"
FIELD_BG = "#1d2742"
FIELD_BORDER = "#2a3558"
TEXT_GREY = "#8f9ab8"
BLUE = "#5b7bff"
GREEN = "#22c55e"
MUTED = "#8c97b2"
TEXT = "#f3f6fc"
LINE = "#2a3552"   

def verify_page(parent):
    body = ctk.CTkFrame(parent, fg_color="transparent")
    body.grid(row=1, column=0, padx=40, pady=20,sticky="nsew",columnspan=2)
    body.grid_columnconfigure((0,1), weight=1)

    ctk.CTkLabel(
            body,
            text="Verify & Reset",
            text_color="White",
            font=ctk.CTkFont(size=25,weight="bold"),
            fg_color="transparent"
        ).grid(row=0,column=0,columnspan=2)
    ctk.CTkLabel(
        body,
        text="OTP Sent Your vishalsharma2472007@gmail.com",
        text_color=TEXT_GREY,
        font=ctk.CTkFont(size=13,weight="bold"),
        fg_color="transparent"
    ).grid(row=1,column=0,columnspan=2,pady=(13,0))

    otp_frame = ctk.CTkFrame(
        body,
        fg_color="green",

    )

    otp_frame.grid(row=2,column=0,columnspan=2,padx=6,sticky="nsew",pady=(15,0))
    otp_frame.grid_columnconfigure((1,6),weight=1,uniform="eq")

    for i in range(6):
        ctk.CT
