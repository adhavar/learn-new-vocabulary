# File description: This file contains the function history_frame(), which displays 3 relevant values from 
# the table 'History': Username, Vocabulary and Score.
# Author: Adhamaryz Vargas
# Date: 11/24/2026

# Imports customtkinter to create the GUI and the widgets on it
import customtkinter as ctk
# Imports all variables from colors. Each variable contains the hexadecimal code of 4 colors
from colors import *
# Imports sqlite to create a database and insert rows to it
import sqlite3

# Creates function history_frame
def history_frame(frame):
    '''
    Generates the frame that displays 3 relevant values from the table 'History': Username, Vocabulary and Score. 
    It allows the user to review what they learned and the score they obtained.

    Arguments:
        frame: The frame where history_frame generated will be placed
    '''

    # Creates the frame history, and places it on the argument frame of the function
    history = ctk.CTkFrame(frame, width = 800, height = 650, fg_color = dark_beige)

    # Creates the label presentation and sets its properties
    title = ctk.CTkLabel(history, width = 50, height = 50, text = "History table", font = ("Chalkboard SE", 28), text_color = dark_blue, fg_color = dark_beige, 
                         justify = "left", anchor = "w") # justify and anchor ensure that the label stays on the left
    title.grid(row = 0, column = 0, sticky = "w", padx = (40, 5), pady = 20) # sticky sticks the title to the "west" (left)


    # SQLite3
    # Creates a connection to sqlite to access the database 'history.db'
    con = sqlite3.connect("history.db")
    # Creates cursor called cur
    cur = con.cursor()

    # Selects all the columns Username, Vocabulary, Score from the table History
    cur.execute("SELECT Username, Vocabulary, Score FROM History")
    # The values selected are saved in table_values using cur.fetchall()
    table_values = cur.fetchall()
    # Closes the connection
    con.close()


    # Creates the table_frame history, and places it on the frame history
    table_frame = ctk.CTkFrame(history, width = 800, height = 650, fg_color = dark_beige)
    table_frame.grid(row = 1, column = 0)

    # Creates the label username_header and sets its properties
    username_header = ctk.CTkLabel(table_frame, width = 50, height = 50, text = "Username", font = ("Chalkboard SE", 20), text_color = dark_blue, fg_color = dark_beige)
    username_header.grid(row = 0, column = 0, padx = (40, 20))

    # Creates the label vocabulary_header and sets its properties
    vocabulary_header = ctk.CTkLabel(table_frame, width = 500, height = 50, text = "Vocabulary", font = ("Chalkboard SE", 20), text_color = dark_blue, fg_color = dark_beige)
    vocabulary_header.grid(row = 0, column = 1, padx = 10)

    # Creates the label score_header and sets its properties
    score_header = ctk.CTkLabel(table_frame, width = 100, height = 50, text = "Score", font = ("Chalkboard SE", 20), text_color = dark_blue, fg_color = dark_beige)
    score_header.grid(row = 0, column = 2)

    # Creates a loop to select specific values in the list table_values, by accessing to them through their index
    for i in range(len(table_values)):
        # Accesses to the score value for each tuple in the list table_values
        score_value = table_values[i][2] # [i] for the tuple, [2] for the index of the value in the tuple

        # Creates the label username_row and sets its properties. The text is the first value in each tuple
        username_row = ctk.CTkLabel(table_frame, width = 50, height = 50, text = table_values[i][0], font = ("Chalkboard SE", 17), text_color = dark_blue, wraplength = 100)
        username_row.grid(row = i + 1, column = 0, padx = (40, 20), pady = (0, 20))

        # Creates the label vocabulary_row and sets its properties. The text is the second value in each tuple
        vocabulary_row = ctk.CTkLabel(table_frame, width = 500, height = 50, text = table_values[i][1], font = ("Chalkboard SE", 17), text_color = dark_blue, wraplength = 500)
        vocabulary_row.grid(row = i + 1, column = 1, padx = 10, pady = (0, 20))

        # Creates the label score_row and sets its properties. The text is the third value in each tuple
        score_row = ctk.CTkLabel(table_frame, width = 100, height = 50, text = f"{score_value}%", font = ("Chalkboard SE", 17), text_color = dark_blue)
        score_row.grid(row = i + 1, column = 2)


    # The function returns history: the frame created initially
    return history