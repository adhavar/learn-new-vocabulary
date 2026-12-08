# File description: This file contains the languages_frame() function, which displays the presentation of the interface and allows the user to choose a language.
# Author: Adhamaryz Vargas
# Date: 11/24/2026

# Imports customtkinter to create the GUI and the widgets on it
import customtkinter as ctk
# Imports all variables from colors. Each variable contains the hexadecimal code of 4 colors
from colors import *

# Creates function languages_frame()
def languages_frame(frame, language_selected):
    '''
    Generates the frame that holds the presentation of the overall application and the section where the user can choose the language they want to learn.
    It contains 9 buttons with pre-established language names and an entry widget to allow the user to select a language that is not listed.
    
    Arguments: 
        frame: The frame where languages_frame generated will be placed.
        language_selected: The function that saves the language selected and shows the next frame.
    '''

    # Creates the frame languages, places it on the argument frame of the function, and sets other parameters
    languages = ctk.CTkFrame(frame, width = 800, height = 650, fg_color = dark_beige)


    # Creates the label presentation2, sets it on the frame languages, and sets other properties
    presentation2 = ctk.CTkLabel(languages, width = 800, height = 50, fg_color = dark_beige, text = "Click on the language you want to learn. If it is not listed, type it!",
                                font = ("Chalkboard SE", 18), wraplength = 350, text_color = dark_blue, justify = "center")
    # Sets presentation2 in a specific position and adds additional space to the bottom of the label
    presentation2.grid(row = 2, column = 0, pady = (80, 15))


    # Creates a frame designed to be in the frame languages, in order to have an independent place to put all the languages buttons
    buttons = ctk.CTkFrame(languages, width = 600, height = 250, fg_color = dark_beige)
    # Sets buttons in a specific position and adds additional space to the bottom of the label
    buttons.grid(row = 3, column = 0)

    # Creates a list with all the languages that will appear in 9 buttons
    languages_list = ["Spanish", "Portuguese", "French", "Mandarin", "Korean", "Thai", "Quechua", "Japanese", "German"]

    # Creates a loop to go over each item in languages_list, by accessing to them through their index
    for i in range(len(languages_list)):
        # Determines the value of the column and row that each button should have to generate 9 buttons (3 buttons x 3 buttons)
        column_n = i % 3
        row_n = i // 3

        # Creates a button for each language, setting the same configuration and function for all.
        # The language selected is passed to the function by using lambda option = languages_list[i]
        language_button = ctk.CTkButton(buttons, width = 200, height = 80, text = f"{languages_list[i]}", font = ("Chalkboard SE", 20), text_color = light_beige, 
                                        bg_color = dark_beige, fg_color = dark_blue,
                                    command = lambda option = languages_list[i] : language_selected(option))
        # Sets the position and gives extra space to language_button
        language_button.grid(row = row_n, column = column_n, padx = 5, pady = 10)


    # Creates an entry for the user to write the language they want to learn, if it is not on any button
    type_it = ctk.CTkEntry(languages, width = 270, height = 40, placeholder_text = "Type other language...", font = ("Chalkboard SE", 15), placeholder_text_color = grey, 
                        justify = "center", bg_color = dark_beige, fg_color = light_beige, text_color = dark_blue, border_color = dark_blue)
    # Sets the position and gives extra space to type_it
    type_it.grid(row = 4, column = 0, pady = (20, 0))

    # Creates a button to submit the text in the entry type_it, it uses the same button the languages buttons use, but the parameter uses get to get the text in type_it
    submit_type_it = ctk.CTkButton(languages, width = 270, height = 40, text = "SUBMIT", font = ("Chalkboard SE", 15), text_color = dark_blue, bg_color = dark_beige,
                            fg_color = grey, command = lambda : language_selected(type_it.get()))
    # Sets the position and gives extra space to submit_type_it
    submit_type_it.grid(row = 5, column = 0)


    # The function returns languages: the frame created initially
    return languages