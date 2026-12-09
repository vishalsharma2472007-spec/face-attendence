import customtkinter as ctk
from helper_function import helper
import theme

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
        text_color=theme.TEXT_GREY,
        font=ctk.CTkFont(size=13,weight="bold"),
        fg_color="transparent"
    ).grid(row=1,column=0,columnspan=2,pady=(13,0))

    helper.make_label(body,"OTP",2,0,theme.TEXT_GREY)
    helper.make_entry(body,3,0,theme.Field_width,theme.FIELD_BG,theme.FIELD_BORDER,"Enter OTP",2)


    def resend_OTP():
        print("OTP SUCCESS FULLY")

    resend_btn = ctk.CTkButton(
        body,
        text=f"Resend OTP {30}s",
        fg_color="transparent",
        hover=False,
        text_color=theme.BLUE,
        corner_radius=0,
        border_width=0,
        font=ctk.CTkFont(size=14,weight="bold"),
        state="disabled",
        command=resend_OTP
    ).grid(row=4,column=0,sticky="w",padx=8,pady=(5,0))
    helper.make_label(body,"Password",5,0,theme.TEXT_GREY)
    helper.make_password(body,6,0,theme.Field_width,theme.FIELD_BG,theme.FIELD_BORDER,theme.TEXT_GREY,"Enter Password",2)
    helper.make_label(body,"Confirm Password",7,0,theme.TEXT_GREY)
    helper.make_password(body,8,0,theme.Field_width,theme.FIELD_BG,theme.FIELD_BORDER,theme.TEXT_GREY,"Enter Confirm Password",2)

    helper.button(body,"Reset Password",theme.BLUE,theme.BLUE,None,9,0)
    helper.anchor_link(body,"< Back",theme.BLUE,10,0,None,"ew",2)
    return body