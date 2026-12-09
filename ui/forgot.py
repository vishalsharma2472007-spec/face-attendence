import customtkinter as ctk
from helper_function import helper
import theme
      
def forget_password(parent,show_page):

    #------------------------------forget card---------------------------

    body = ctk.CTkFrame(parent, fg_color="transparent")
    body.grid(row=1, column=0, padx=40, pady=20,sticky="nsew",columnspan=2)
    body.grid_columnconfigure((0,1), weight=1)


    #---------------------------------key frame---------------------------------

    key_frame = ctk.CTkFrame(
    body,
    width=60,
    height=60,
    corner_radius=30,
    fg_color="#26335A"
    )

    key_frame.grid(row=0, column=0, pady=(0, 14), columnspan=2)
    key_frame.grid_propagate(False)

    ctk.CTkLabel(
    key_frame,
    text="🔑",
    fg_color="transparent",
    text_color="white",
    font=ctk.CTkFont(size=26)
    ).place(relx=0.5, rely=0.5, anchor="center")


    ctk.CTkLabel(
        body,
        text="Forgot Password",
        text_color="White",
        font=ctk.CTkFont(size=25,weight="bold"),
        fg_color="transparent"
    ).grid(row=1,column=0,columnspan=2)

    #------------------------------email/mobile segment-------------------------------

    mode = {"v":"email"}
    def change_mode(choice):
            mode["v"] = choice
            if choice == "Email":
                label.configure(text="Registered Email")
                entry.configure(placeholder_text="Enter Email")
            else:
                label.configure(text="Registered Mobile Number")
                entry.configure(placeholder_text="10 digit mobile number")

    segment = ctk.CTkSegmentedButton(
        body,
        values=["Email","Mobile"],
        height=38,
        selected_color=theme.BLUE,
        selected_hover_color=theme.BLUE,
        fg_color=theme.FIELD_BG,
        corner_radius=12,
        text_color=theme.TEXT,
        font=ctk.CTkFont(size=14,weight="bold"),
        unselected_color=theme.FIELD_BG,
        unselected_hover_color=theme.LINE,
        command=change_mode

    )
    segment.grid(row=3,column=0,columnspan=2,sticky="ew",pady=18)

    segment.set("Email")

    #---------------------------email/mobile field-----------------------------

    label = ctk.CTkLabel(body,
                         text="Registered Email",
                         text_color=theme.TEXT_GREY,
                         fg_color="transparent",
                         font=ctk.CTkFont(size=14,weight="bold"))
    label.grid(row=4,column=0,sticky="w",padx=4,pady=(18,0))
    entry = ctk.CTkEntry(body,
                         width=theme.Field_width,
                         height=44,
                         corner_radius=10,
                         fg_color=theme.FIELD_BG,
                         bg_color="transparent",
                         border_color=theme.FIELD_BORDER,
                         text_color=theme.TEXT,
                         placeholder_text="Enter Email")
                                                  
    entry.grid(row=5,column=0,columnspan=2,sticky="ew",padx=4,pady=(18,0))

    #-----------------------------send otp buttton-----------------------------

    helper.button(body,"Send OTP",theme.BLUE,theme.BLUE,None,6,0,0)

    #--------------------------------back to login button----------------------

    helper.anchor_link(body,'< Back to Login',theme.BLUE,7,0,lambda:show_page("login"),"ew",2)

    return body
    

    

