import customtkinter as ctk
import helper_function.helper as helpers
import theme



def registration(parent,show_page):

    card = ctk.CTkFrame(parent, corner_radius=22, fg_color=theme.CARD_BG)
    card.grid(row=0, column=0, padx=40, pady=20,sticky="nsew")
    card.grid_columnconfigure((0, 1), weight=1, uniform="cols") 

    #-----------------------------title---------------------------------

    ctk.CTkLabel(card,text="Registration",font=ctk.CTkFont(size=28, weight="bold"),
                text_color="white").grid(row=0,column=0,columnspan=2,sticky="w",
                                        padx=20, pady=(25, 0))

    ctk.CTkLabel(card, text="Create a new account",
                font=ctk.CTkFont(size=13), text_color=theme.TEXT_GREY).grid(
        row=1, column=0, columnspan=2, sticky="w", padx=20, pady=(0, 8))


    #-------------------------Full name--------------------------------

    helpers.make_label(card,"Full Name",2,0,theme.TEXT_GREY)
    name_entry = helpers.make_entry(card,3,0,theme.Field_width,theme.FIELD_BG,theme.FIELD_BORDER,"Enter Full Name")

    #-------------------------Mobile Number------------------------------------

    helpers.make_label(card,"Mobile Number",2,1,theme.TEXT_GREY)
    mobile_entry = helpers.make_entry(card,3,1,theme.Field_width,theme.FIELD_BG,theme.FIELD_BORDER,"Enter Mobile Number")

    #-------------------------Email Entry---------------------------------------

    helpers.make_label(card,"Email",5,0,theme.TEXT_GREY)
    email_entry = helpers.make_entry(card,6,0,theme.Field_width,theme.FIELD_BG,theme.FIELD_BORDER,"Enter Email",2)

    #----------------------------desingation menu------------------------------

    helpers.make_label(card,"Designation",7,0,theme.TEXT_GREY)
    designation_menu = helpers.make_dropdown(card,["Principal / HOD", "Teacher"],"Select Designation",8,0,theme.Field_width,theme.FIELD_BG,theme.FIELD_BORDER)

    #---------------------------department menu-----------------------------------
    helpers.make_label(card,"Department",7,1,theme.TEXT_GREY)
    dept_menu = helpers.make_dropdown(card,["Computer Science", "Information Technology","Electronics"],"Select Department",8,1,theme.Field_width,theme.FIELD_BG,theme.FIELD_BORDER)

    #----------------------------password------------------------------------------
    helpers.make_label(card,"Password",9,0,theme.TEXT_GREY)
    password_entry = helpers.make_password(card,10,0,theme.Field_width,theme.FIELD_BG,theme.FIELD_BORDER,theme.TEXT_GREY,"Enter Password")

    #----------------------------Confirm Password-----------------------------------

    helpers.make_label(card,"Confirm Password",9,1,theme.TEXT_GREY)
    confirm_pass = helpers.make_password(card,10,1,theme.Field_width,theme.FIELD_BG,theme.FIELD_BORDER,theme.TEXT_GREY,"Enter Confirm Password")


    #------------------------------strenght bars----------------------------------------

    strength_frame = ctk.CTkFrame(card, fg_color="transparent")
    strength_frame.grid(row=11, column=0, columnspan=2, sticky="ew", padx=20, pady=(18, 0))


    strength_frame.grid_columnconfigure((0, 1, 2, 3), weight=1, uniform="bars")


    strength_text = ctk.CTkFrame(card, fg_color="transparent")
    strength_text.grid(row=12, column=0, columnspan=2, sticky="w", padx=20, pady=(8, 0))


    ctk.CTkLabel(strength_text, text="Password strength:", font=ctk.CTkFont(size=12),
                text_color=theme.TEXT_GREY).pack(side="left")
    strength_label = ctk.CTkLabel(strength_text, text="", font=ctk.CTkFont(size=12, weight="bold"))
    strength_label.pack(side="left", padx=4)

    #------------------------------strength bars color checking---------------------------------

    bars = [] 
    for i in range(4):
        bar = ctk.CTkFrame(strength_frame, height=6, corner_radius=3, fg_color=theme.FIELD_BG)
        bar.grid(row=0, column=i, sticky="ew", padx=3)
        bars.append(bar)

    def check_strength(event=None):
        pwd = password_entry.get()
        score = 0
        if len(pwd) >= 8:
            score += 1                                 
        if any(ch.isdigit() for ch in pwd):
            score += 1                                  
        if any(ch.isupper() for ch in pwd):
            score += 1                                 
        if any(not ch.isalnum() for ch in pwd):
            score += 1                               

        if pwd == "":
            score = 0

        names = ["", "Weak", "Fair", "Good", "Strong"]
        colors = [theme.TEXT_GREY, "#ef4444", "#f59e0b", "#84cc16", theme.GREEN]

        for i in range(4):
            if i < score:
                bars[i].configure(fg_color=colors[score])
            else:
                bars[i].configure(fg_color=theme.FIELD_BG)

        strength_label.configure(text=names[score], text_color=colors[score])

    password_entry.bind("<KeyRelease>", check_strength)


    #------------------------------terms condition--------------------------------------------------------------

    terms_check = helpers.check_box(card,"I agree to the college Terms & Privacy Policy","#c4cbe0",theme.BLUE,theme.BLUE,13,0)

    def register():
        print("Name:", name_entry.get())
        print("Mobile:", mobile_entry.get())
        print("Email:", email_entry.get())
        print("Designation:", designation_menu.get())
        print("Department:", dept_menu.get())
        print("Terms accepted:", terms_check.get())  

    helpers.button(card,"Register",theme.BLUE,theme.BLUE,register,14,0)

    

    #-------------------------------bottom switch to login-------------------------------------------------------------
    
    bottom = ctk.CTkFrame(card, fg_color="transparent")
    bottom.grid(row=15, column=0,columnspan=2,pady=(18,8))
    ctk.CTkLabel(bottom, text="Already have a account?", text_color=theme.TEXT_GREY,
                 font=ctk.CTkFont(size=13)).grid(row=0, column=0)
    ctk.CTkButton(bottom, text="Login here", width=0, height=20,
                  fg_color="transparent", hover=False, text_color=theme.BLUE,
                  font=ctk.CTkFont(size=13, weight="bold"),
                  command=lambda: show_page("login")
                  ).grid(row=0, column=1, padx=6)


    #---------------------------------return card--------------------------------------------------
    
    return card