
import tkinter as tk 

# Create the main application window


window = tk.Tk()

# Set the title of the window

window.title ("NetCheck - Network Troubleshooting ToolKit")


# sets the the size of the windows/dimensions 

window.geometry("900x600")

# sets the background color of the window

window.configure(bg = "#07182B")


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

