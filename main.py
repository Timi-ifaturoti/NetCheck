
import tkinter as tk 

import customtkinter as ctk

from PIL import Image


# Create the main application window


window = tk.Tk()

# Set the title of the window

window.title ("NetCheck - Network Troubleshooting ToolKit")


# sets the the size of the windows/dimensions 

window.geometry("900x600")

# sets the background color of the window

window.configure(bg = "#07182B")

#Creation of my side bar 

sidebar = tk.Frame(
    window, bg = "#030D1A",
     width = 200,
     height = 600
)

# Positioning the sidebar on the left side of the window
    
sidebar.pack(side = "left", fill = "y")

#prevents the sidebar from shirking

sidebar.pack_propagate(False)

# Create my application name  application name
logo = tk.Label(
    sidebar,
    text="◉ NetCheck",
    font=("Helvetica", 23, "bold"),
    fg="#1597E5",
    bg="#030D1A"
)

# Position the application name
logo.pack(pady=(30, 5))

# Creates the subtitle
subtitle = tk.Label(
    sidebar,
    text="Network Troubleshooting Toolkit",
    font=("Helvetica", 9),
    fg="#FFFFFF",
    bg="#030D1A"
)

# Position the subtitle
subtitle.pack()

# Load the Home button icon
home_icon = ctk.CTkImage(
    light_image=Image.open("home_icon.png"),
    size=(22, 22)
)

# Create the Home navigation button
home_button = ctk.CTkButton(
    sidebar,
    text="Home",
    image=home_icon,
    compound="left",
    font=("Helvetica", 16),
    text_color="#FFFFFF",
    fg_color="#1597E5",
    hover_color="#0878C9",
    corner_radius=10,
    height=44,
    anchor="w"
)

# Position the Home button
home_button.pack(fill="x", padx=15, pady=(25, 5))


# Create the IP Configuration navigation button
ip_button = ctk.CTkButton(
    sidebar,
    text="IP info",
    font=("Helvetica", 16),
    text_color="#FFFFFF",
    fg_color="#030D1A",
    hover_color="#123653",
    corner_radius=10,
    height=44,
    anchor="w"
)

# Position the IP Configuration button
ip_button.pack(fill="x", padx=15, pady=5)


# Creating my heading 

Heading = tk.Label(
    window, 
    text = "Welcome to NetCheck - Your Network Troubleshooting Toolkit", 
    font = ("Helvetica", 16, "bold"),
    fg = "White" ,
    bg = "#07182B"
)

#places my heading in the window 

Heading.pack(pady = 40)

# This acatually starts the window

window.mainloop()

