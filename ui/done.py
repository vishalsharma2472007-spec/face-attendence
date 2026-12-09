import customtkinter as ctk
from helper_function import helper
import theme  

def done_page(parent):
    body = ctk.CTkFrame(parent, fg_color="transparent")
    body.grid(row=1, column=0, padx=40, pady=20,sticky="nsew",columnspan=2)
    body.grid_columnconfigure((0,1), weight=1)

    tick_frame = ctk.CTkFrame(
        body,
        width=80,
        height=80,
        corner_radius=50,
        fg_color=theme.GREEN
        )
    
    tick_frame.grid(row=0, column=0, pady=(0, 14), columnspan=2)
    tick_frame.grid_propagate(False)
    
    ctk.CTkLabel(
        tick_frame,
        text="✓",
        fg_color="transparent",
        text_color=theme.TEXT,
        font=ctk.CTkFont(size=30)
        ).place(relx=0.5, rely=0.5, anchor="center")
    
    ctk.CTkLabel(
            body,
            text="Password Reset Successfully!",
            text_color="White",
            font=ctk.CTkFont(size=25,weight="bold"),
            fg_color="transparent"
        ).grid(row=1,column=0,columnspan=2)
    helper.button(body,"Go To Login",theme.BLUE,theme.BLUE,None,2,0,0)
    return body
