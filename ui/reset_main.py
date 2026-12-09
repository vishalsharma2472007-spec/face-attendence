import customtkinter as ctk
import theme
from forgot import forget_password
from verify import verify_page
from done import done_page

def main_card(parent,show_page):

    #-------------------------card--------------------------------------
    card = ctk.CTkFrame(parent, corner_radius=22, fg_color=theme.CARD_BG)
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
            bg, txt, name_color, weight = theme.GREEN, "✓", theme.MUTED, "normal"
        elif n == active:                    
            bg, txt, name_color, weight = theme.BLUE, str(n), theme.TEXT, "bold"
        else:                                
            bg, txt, name_color, weight = theme.FIELD_BG, str(n), theme.MUTED, "normal"

        ctk.CTkLabel(bar, text=txt, width=30, height=30, corner_radius=15,
                    fg_color=bg, text_color="white",
                    font=ctk.CTkFont(size=14, weight="bold")).grid(row=0, column=i * 2)
        
        ctk.CTkLabel(bar, text=names[i], text_color=name_color,
                    font=ctk.CTkFont(size=12, weight="bold")).grid(row=1, column=i * 2, pady=(6, 0))
        
        if i < 2:
            ctk.CTkFrame(bar, height=2, corner_radius=0,
                        fg_color=theme.GREEN if n < active else theme.LINE
                        ).grid(row=0, column=i * 2 + 1, sticky="ew")

    
    #--------------------------pages-----------------------------------------
    
    
    forget_password(card,show_page)
    # verify_page(card)
    # done_page(card)

    return card
