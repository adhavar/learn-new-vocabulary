# File description: This file contains the code for the topics_frame function, which allows the user to choose a topic.
# Author: Adhamaryz Vargas
# Date: 11/24/2026

# Imports customtkinter to create the GUI and the widgets on it
import customtkinter as ctk
# Imports all variables from colors. Each variable contains the hexadecimal code of 4 colors
from colors import *

# Creates function topics_frame
def topics_frame(frame, topic_selected):
    '''
    Generates the frame that holds the topics that the user can choose to learn vocabulary related to.
    It contains 6 buttons with pre-established topic names.
    
    Arguments: frame, topic_selected
        frame: The frame where topics_frame generated will be placed.
        topic_selected: The function that saves the topic selected and shows the next frame.
    '''

    # Creates the frame topics, placing it on the argument frame of the function, and sets other parameters
    topics = ctk.CTkFrame(frame, width = 800, height = 650, fg_color = dark_beige)


    # Creates the label welcome, setting the place it will go in and other properties
    choose = ctk.CTkLabel(topics,  width = 800, height = 50, text = "Choose the topic you want the vocabulary related to:", font = ("Chalkboard SE", 25), 
                        fg_color = dark_beige, text_color = dark_blue, justify = "center", wraplength = 400)
    # Sets the position and gives extra space to choose
    choose.grid(row = 0, column = 0, pady = (25,15))


    # Creates a frame designed to be in the frame topics, in order to have an independent place to put all the topic options buttons
    options_frame = ctk.CTkFrame(topics, width = 200, height = 500, fg_color = dark_beige)
    # Sets the position and gives extra space to options_frame
    options_frame.grid(row = 1, column = 0, pady = (5, 20))

    # Creates a list with all the topic options that will appear in 6 buttons
    options_list = ["Food", "Travel", "School", "Every day conversation", "Sports", "Work"]

    # Initializes the variable row_n, which will determine the row number of each button
    # The buttons will appear in a single column, so the column variable is the same for all
    row_n = 0

    # Creates a loop to go over each item in options_list, by accessing to them through their index
    for i in range(len(options_list)):
        # Creates a button for each topic, setting the same configuration and function for all.
        # The topic selected is passed to the function by using lambda option = options_list[i]
        option_button = ctk.CTkButton(options_frame, width = 500, height = 70, font = ("Chalkboard SE", 19), text_color = light_beige, fg_color = dark_blue,
                                        text = f'{options_list[i]}', command = lambda option = options_list[i] : topic_selected(option))
        # Sets the position and gives extra space to option_button
        option_button.grid(row = row_n, column = 0, pady = 7)

        # Adds 1 to row_n after each iteration, in order for the buttons to appear in different rows
        row_n += 1


    # The function returns topics: the frame created initially
    return topics