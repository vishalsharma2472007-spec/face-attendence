import customtkinter as ctk
from register import registration
from login import login
from reset_main import main_card


#------------------Basic setting--------------------

root = ctk.CTk()
root.title("Face Attendence System")
root.geometry("1024x800")
ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

#----------grid configuration-----------------

root.grid_columnconfigure((0,1),weight=1,uniform="Panel")
root.grid_rowconfigure(0,weight=1)

#-----------basic color---------------------

LEFT_BG = "#1e2a7a"
RIGHT_BG = "#0d1220"
GREEN = "#22c55e"


#----------------left panel create-------------------

left_frame = ctk.CTkFrame(root,
                          fg_color=LEFT_BG,
                          corner_radius=0,
                          bg_color=LEFT_BG)
left_frame.grid(row=0,column=0,sticky="nsew")

#-------------------logo and name---------------------

header = ctk.CTkFrame(left_frame, fg_color="transparent")
header.place(x=40, y=30)

#--------------------------logo-----------------------

logo_box = ctk.CTkFrame(header, width=42, height=42, corner_radius=10, fg_color="white")
logo_box.pack(side="left")
logo_box.pack_propagate(False)

logo_icon = ctk.CTkFrame(logo_box, width=24, height=16, corner_radius=4,
                         fg_color="white", border_width=2, border_color="#2a3a9c")
logo_icon.place(relx=0.5, rely=0.5, anchor="center")

logo_line = ctk.CTkFrame(logo_icon, width=2, height=16, corner_radius=0, fg_color="#2a3a9c")
logo_line.place(relx=0.5, rely=0.5, anchor="center")


#--------------------------name------------------------------

name_frame = ctk.CTkFrame(header, fg_color="transparent")
name_frame.pack(side="left", padx=(12, 0))
ctk.CTkLabel(name_frame, text="Mahamaya Polytechnic",
             font=ctk.CTkFont(size=17, weight="bold"), text_color="white").pack(anchor="w")
ctk.CTkLabel(name_frame, text="of Information Technology",
             font=ctk.CTkFont(size=12), text_color="#b8c0ff").pack(anchor="w")

#----------------------face picture -------------------------

canvas = ctk.CTkCanvas(left_frame, width=220, height=220, bg=LEFT_BG, highlightthickness=0)
canvas.pack(pady=(100, 0))
corner_color = "#a9b6ff"
canvas.create_line(2, 30, 2, 2, 30, 2, fill=corner_color, width=4)
canvas.create_line(190, 2, 218, 2, 218, 30, fill=corner_color, width=4)
canvas.create_line(2, 190, 2, 218, 30, 218, fill=corner_color, width=4)
canvas.create_line(190, 218, 218, 218, 218, 190, fill=corner_color, width=4)

canvas.create_oval(18, 18, 202, 202, fill="#222f7a", outline="#4a5bd0")      
canvas.create_arc(45, 165, 175, 245, start=0, extent=180, fill="#5a6fc4", outline="") 
canvas.create_rectangle(98, 120, 122, 165, fill="#c49a7a", outline="")        
canvas.create_oval(78, 62, 142, 140, fill="#deb896", outline="")             
canvas.create_arc(76, 56, 144, 112, start=0, extent=180, fill="#2a2220", outline="")  
canvas.create_oval(95, 92, 101, 98, fill="#222222", outline="")                
canvas.create_oval(119, 92, 125, 98, fill="#222222", outline="")         
canvas.create_arc(100, 100, 120, 118, start=200, extent=140,
                  style="arc", outline="#a05a3c", width=2)    


#------------------------title & subtitle----------------------

ctk.CTkLabel(left_frame, text="Smart Face Attendance",
             font=ctk.CTkFont(size=32, weight="bold"), text_color="white").pack(pady=(25, 5))
ctk.CTkLabel(left_frame, text="Automated, contactless attendance system for colleges",
             font=ctk.CTkFont(size=13), text_color="#c4cbff").pack()


#-----------------feature frame------------------------------

features_frame = ctk.CTkFrame(left_frame, fg_color="transparent")
features_frame.pack(pady=30)

features = [
    "Only authorised staff can register",
    "Secure and contactless attendance",
    "Strong password policy",
    "Activity log for every login",
]

for text in features:
    row = ctk.CTkFrame(features_frame, fg_color="transparent")
    row.pack(anchor="w", pady=6)
    ctk.CTkLabel(row, text="✓", width=24, height=24, corner_radius=12,
                 fg_color="#2a6a8a", text_color=GREEN,
                 font=ctk.CTkFont(size=12, weight="bold")).pack(side="left")
    ctk.CTkLabel(row, text=text, font=ctk.CTkFont(size=14),
                 text_color="#e3e7ff").pack(side="left", padx=12)

#-------------------copyright-------------------------------

ctk.CTkLabel(left_frame, text="© 2026 Mahamaya Polytechnic of Information Technology",
             font=ctk.CTkFont(size=13), text_color="#8d98d8").pack(side="bottom", pady=15)


#--------------------right panel-------------------------------

right_frame = ctk.CTkFrame(root, corner_radius=0, fg_color=RIGHT_BG,bg_color=RIGHT_BG)
right_frame.grid(row=0,column=1,sticky="nsew")
right_frame.grid_rowconfigure(0, weight=1)
right_frame.grid_columnconfigure(0, weight=1)




#-------------------------------page switching---------------------------------------------------------


pages = {}




def show_page(page_name):
    for frame in pages.values():
        frame.grid_remove()
    pages[page_name].grid()


pages["login"] = login(right_frame,show_page)
pages["register"] = registration(right_frame,show_page)
pages["forgot"] = main_card(right_frame,show_page)


#------------------------internly register show------------------------------------------------------
show_page("register")
# main_card(right_frame,show_page)


if __name__ == "__main__":
    root.mainloop()
