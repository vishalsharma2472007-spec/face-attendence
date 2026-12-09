import customtkinter as ctk
from forgot import forget_password
from verify import verify_page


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

def main_card(parent,show_page):

    #-------------------------card--------------------------------------
    card = ctk.CTkFrame(parent, corner_radius=22, fg_color=CARD_BG)
    card.grid(row=0, column=0, padx=40, pady=20,sticky="ew")
    card.grid_columnconfigure((0, 1), weight=1, uniform="cols") 


    #---------------------------bar-------------------------------------

    bar = ctk.CTkFrame(card, fg_color="transparent", width=380, height=64)
    bar.grid(row=0, column=0, padx=50, pady=(36, 0),columnspan=2)
    bar.grid_propagate(False)                 
    bar.grid_columnconfigure((1, 3), weight=1) 

    active = 1                      
    names = ["Verify", "Reset", "Done"]

    for i in range(3):
        n = i + 1
        if n < active:                      
            bg, txt, name_color, weight = GREEN, "✓", MUTED, "normal"
        elif n == active:                    
            bg, txt, name_color, weight = BLUE, str(n), TEXT, "bold"
        else:                                
            bg, txt, name_color, weight = FIELD_BG, str(n), MUTED, "normal"

        ctk.CTkLabel(bar, text=txt, width=30, height=30, corner_radius=15,
                    fg_color=bg, text_color="white",
                    font=ctk.CTkFont(size=14, weight="bold")).grid(row=0, column=i * 2)
        
        ctk.CTkLabel(bar, text=names[i], text_color=name_color,
                    font=ctk.CTkFont(size=12, weight="bold")).grid(row=1, column=i * 2, pady=(6, 0))
        
        if i < 2:
            ctk.CTkFrame(bar, height=2, corner_radius=0,
                        fg_color=GREEN if n < active else LINE
                        ).grid(row=0, column=i * 2 + 1, sticky="ew")

    
    #--------------------------pages-----------------------------------------
    # forget_password(card,show_page)
    verify_page(card)

    return card
