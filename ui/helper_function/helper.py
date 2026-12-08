import customtkinter as ctk
#----------------------label creating module------------------------------

def make_label(parent,text,row,col,color,columnspan=1):
    return ctk.CTkLabel(parent,text=text,text_color=color,
                 font=ctk.CTkFont(size=12,weight="bold")
                 ).grid(row=row,column=col,columnspan=columnspan,
                        sticky="w", padx=20, pady=(8, 0))

#----------------------Entry creating module-----------------------------------

def make_entry(parent,row, col,width,fg_color,b_color,placeholder, colspan=1):
    entry = ctk.CTkEntry(parent, width=width, height=44, corner_radius=10,
                         fg_color=fg_color, border_color=b_color, text_color="white",placeholder_text=placeholder)
    entry.grid(row=row, column=col, columnspan=colspan, sticky="ew", padx=20, pady=(4, 0))
    return entry

#--------------------------------dropdown creating module----------------------------------

def make_dropdown(parent,values, default_text, row, col,width,fg_color,b_color):
    menu = ctk.CTkOptionMenu(parent, values=values, width=width, height=44,
                             corner_radius=10, fg_color=fg_color,
                             button_color=fg_color, button_hover_color=b_color,
                             dropdown_fg_color=fg_color,dropdown_hover_color=b_color,
                             dropdown_text_color="white",
                             text_color="white")
    menu.set(default_text)
    menu.grid(row=row, column=col, sticky="ew", padx=20, pady=(4, 0))
    return menu

#------------------------------------toggle password module-----------------------------

def toggle_password(entry):
    if entry.cget("show") == "•":
        entry.configure(show="")
    else:
        entry.configure(show="•")

#------------------------------------password entry create module---------------------------

def make_password(parent,row, col,width,fg_color,b_color,color,placeholder,colspan = 1):
    box = ctk.CTkFrame(parent, width=width, height=44, corner_radius=10,
                       fg_color=fg_color, border_width=2, border_color=b_color)
    box.grid(row=row, column=col, sticky="ew", padx=20, pady=(4, 0),columnspan=colspan)
    box.pack_propagate(False)

    entry = ctk.CTkEntry(box, show="•", fg_color="transparent", border_width=0,
                         text_color="white",placeholder_text=placeholder)
    entry.pack(side="left", fill="both", expand=True, padx=(5, 0))

    eye = ctk.CTkButton(box, text="👁", width=30, fg_color="transparent",
                        hover_color=fg_color, text_color=color,
                        command=lambda:toggle_password(entry))
    eye.pack(side="right", padx=5)
    return entry


#-------------------------------checkbox creating module-----------------------------

def check_box(parent,text,color,fg_color,h_color,row,col,colspan=2):
    terms_check = ctk.CTkCheckBox(parent, text=text,
                              font=ctk.CTkFont(size=14), text_color=color,
                              fg_color=fg_color, hover_color=h_color,
                              checkbox_width=20, checkbox_height=20)
    terms_check.grid(row=row, column=col, columnspan=colspan, sticky="w", padx=20, pady=(18, 0))
    return terms_check

#----------------------------button creating module---------------------------------------

def button(parent,text,fg_color,h_color,command,row,col,pad=20):
    btn = ctk.CTkButton(parent, text=text, height=44, corner_radius=10,
                             fg_color=fg_color, hover_color=h_color,
                             font=ctk.CTkFont(size=15, weight="bold"),
                             command=command)
    btn.grid(row=row, column=col, columnspan=2, sticky="ew", padx=pad, pady=(20, 0))


#-------------------------------create link button module--------------------------------------

def anchor_link(parent,text,color,row,col,command,sticky ="e",colspan=1):
    link = ctk.CTkButton(
        parent,
        text=text,
        fg_color="transparent",
        hover=False,
        text_color=color,
        font=ctk.CTkFont(size=14,weight="bold"),
        command=command,
        corner_radius=0,
        border_width=0,
    )
    link.grid(row=row, column=col, columnspan=colspan, sticky=sticky, padx=20, pady=(18, 0))


#-------------------------------------page switch ----------------------------

   