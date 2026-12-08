# File description: This file contains the username_frame() function, which displays the presentation of the interface and allows the user to write their username.
# Author: Adhamaryz Vargas
# Date: 11/24/2026

# Imports customtkinter to create the GUI and the widgets on it
import customtkinter as ctk
# Imports all variables from colors
from colors import *

# Creates function username_frame()
def username_frame(frame, to_language):
    '''
    Generates the frame that holds the entry widget that allows the user to enter the username of their choice.

    Arguments:
        frame: The frame where languages_frame generated will be placed.
        to_language: The function called when the user submits their username.
    '''

    # Creates the frame presentation, places it on the argument frame of the function, and sets other parameters
    presentation = ctk.CTkFrame(frame, width = 800, height = 650, fg_color = dark_beige)

    # Creates the label message, sets it on the frame presentation, and sets other properties
    message = ctk.CTkLabel(presentation,  width = 800, height = 50, text = "Welcome!", font = ("Chalkboard SE", 55), fg_color = dark_beige, 
                            text_color = dark_blue, justify = "center")
    # Sets message in a specific position (row = 0, column = 0), pady adds 45 px to the top of the label and 5 px to the bottom
    message.grid(row = 0, column = 0, pady = (90,10))

    # Creates the label presentation1, sets it on the frame presentation, and sets other properties
    presentation1 = ctk.CTkLabel(presentation, width = 800, fg_color = dark_beige, text = "With this application you will be able to learn new vocabulary and test your knowledge!",
                                font = ("Chalkboard SE", 18), wraplength = 600, text_color = dark_blue, justify = "center")
    # Sets presentation1 in a specific position and adds additional space to the bottom of the label
    presentation1.grid(row = 1, column = 0, pady = (0, 40))
    # Adjusts the ._label component to add additional space within the label pady, so that descending letters like 'g' are not cut off on the bottom
    presentation1._label.configure(pady = 4)


    # Creates the label presentation2, sets it on the frame presentation, and sets other properties
    presentation2 = ctk.CTkLabel(presentation, width = 800, height = 50, fg_color = dark_beige, text = "Before starting, please enter a username to identify your progress. " \
                                "Make sure to type a username that you will remember!", font = ("Chalkboard SE", 18), wraplength = 500, text_color = dark_blue, justify = "center")
    # Sets presentation2 in a specific position and adds additional space to the bottom of the label
    presentation2.grid(row = 2, column = 0, pady = (0, 10))

    # Creates an entry for the user to enter their username
    type_username = ctk.CTkEntry(presentation, width = 270, height = 40, placeholder_text = "Type your username...", font = ("Chalkboard SE", 15), placeholder_text_color = grey, 
                        justify = "center", bg_color = dark_beige, fg_color = light_beige, text_color = dark_blue, border_color = dark_blue)
    # Sets the position and gives extra space to type_username
    type_username.grid(row = 3, column = 0, pady = (20, 0))

    # Creates a button to submit the text in the entry type_username
    submit_type_username = ctk.CTkButton(presentation, width = 270, height = 40, text = "SUBMIT", font = ("Chalkboard SE", 15), text_color = dark_blue, bg_color = dark_beige,
                            fg_color = grey, command = lambda : to_language(type_username.get()))
    # Sets the position and gives extra space to submit_type_username
    submit_type_username.grid(row = 4, column = 0)


    # The function returns presentation: the frame created initially
    return presentation