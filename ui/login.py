import customtkinter as ctk
import helper_function.helper as helpers
import theme

def login(parent,show_page):

    card = ctk.CTkFrame(parent, corner_radius=22, fg_color=theme.CARD_BG)
    card.grid(row=0, column=0, padx=40, pady=20,sticky="ew")
    card.grid_columnconfigure((0, 1), weight=1, uniform="cols") 

    #-----------------------------title---------------------------------


    ctk.CTkLabel(card,text="Welcome Back",font=ctk.CTkFont(size=28, weight="bold"),
                text_color="white").grid(row=0,column=0,columnspan=2,sticky="w",
                                        padx=20, pady=(25, 0))

    ctk.CTkLabel(card, text="Login Your Account",
                font=ctk.CTkFont(size=13), text_color=theme.TEXT_GREY).grid(
        row=1, column=0, columnspan=2, sticky="w", padx=20, pady=(0, 37))

       
    #-------------------------Email/Mobile--------------------------------


    helpers.make_label(card,"Email/Mobile",3,0,theme.TEXT_GREY)
    email_entry = helpers.make_entry(card,4,0,theme.Field_width,theme.FIELD_BG,theme.FIELD_BORDER,"Enter Email/Mobile Number",2)

    
    #----------------------------Password-----------------------------------


    helpers.make_label(card,"Password",5,0,theme.TEXT_GREY)
    password = helpers.make_password(card,6,0,theme.Field_width,theme.FIELD_BG,theme.FIELD_BORDER,theme.TEXT_GREY,"Enter Password",2)
    

    #--------------------------remeber----------------------------------------

    remeber = helpers.check_box(card,"Remeber me","#c4cbe0",theme.BLUE,theme.BLUE,7,0,1)
    def logins():
        print("login")

    #--------------------------forget Password---------------------
    
    helpers.anchor_link(card,"Forgot Password",theme.BLUE,7,1,lambda:show_page("forgot"))

    #-------------------------login button-----------------------------

    helpers.button(card,"Login",theme.BLUE,theme.BLUE,logins,8,0)

    #---------------------------or---------------------------------

    or_frame = ctk.CTkFrame(
        card,
        fg_color="transparent"
    )
    or_frame.grid(row=9,column=0,columnspan=2,sticky="ew", padx=20, pady=(18, 0))
    or_frame.grid_columnconfigure((0,2), weight=1)
    ctk.CTkFrame(or_frame, height=4, corner_radius=3, fg_color=theme.FIELD_BG).grid(row=0, column=0, sticky="ew", padx=3)
    ctk.CTkLabel(or_frame,text="OR",text_color=theme.TEXT_GREY).grid(row=0, column=1, sticky="ew", padx=3)
    ctk.CTkFrame(or_frame, height=4, corner_radius=3, fg_color=theme.FIELD_BG).grid(row=0, column=2, sticky="ew", padx=3)



    #----------------------------bottom switch to register-----------------------------------

    bottom = ctk.CTkFrame(card, fg_color="transparent")
    bottom.grid(row=10, column=0,columnspan=2,pady=(13,15))
    ctk.CTkLabel(bottom, text="New User?", text_color=theme.TEXT_GREY,
                 font=ctk.CTkFont(size=13)).grid(row=0, column=0)
    ctk.CTkButton(bottom, text="Register here", width=0, height=20,
                  fg_color="transparent", hover=False, text_color=theme.BLUE,
                  font=ctk.CTkFont(size=13, weight="bold"),
                  command=lambda: show_page("register")
                  ).grid(row=0, column=1, padx=6)

    #-------------------------------return card---------------------------------------------------
    
    return card

    

 

    