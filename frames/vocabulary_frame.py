# File description: This file contains the code for the vocabulary_frame function, which shows 10 vocabulary words in the language chosen, the translation for each word,
# a sentence using the word, and the translation of the sentence. It also creates and shows a button that allows the user to take the quiz.
# Author: Adhamaryz Vargas
# Date: 11/24/2026

# Imports customtkinter to create the GUI and the widgets on it
import customtkinter as ctk
# Imports all variables from colors. Each variable contains the hexadecimal code of 4 colors
from colors import *

# Creates function vocabulary_frame
def vocabulary_frame(frame, vocabulary_generated, take_quiz):
    '''
    Generates the frame that holds 10 vocabulary words, their translation, a sentence in the language selected for each
    vocabulary word, and the translation of each sentence.
    
    Arguments: 
        frame: The frame where topics_frame generated will be placed.
        vocabulary_generated: Variable that contains a list of dictionaries with the generated vocabulary.
        take_quiz: The method that allows the user to move to the first quiz frame.
    '''

    # Creates the frame vocabulary, places it on the argument frame of the function, and sets other parameters
    vocabulary = ctk.CTkFrame(frame, width = 800, height = 650, fg_color = dark_beige)


    # Two frames are created: top_frame and bottom_frame, which help me place widgets easily

    # Creates top_frame, where the title of the frame and the quiz_button are placed
    top_frame = ctk.CTkFrame(vocabulary, width = 800, height = 50, fg_color = dark_beige)
    # Sets the position and gives extra space to top_frame
    top_frame.grid(row = 0, column = 0)

    # Creates the label title, sets it on top_frame, and sets other properties
    title = ctk.CTkLabel(top_frame, width = 520, height = 30, text = "Vocabulary", font = ("Chalkboard SE", 28), fg_color = dark_beige, text_color = dark_blue, 
                         justify = "left", anchor = "w")
    # Sets the position and gives extra space to title. sticky is used to stick the title to the "west", which is basically to the left
    title.grid(row = 0, column = 0, pady = (15,20), padx = (5, 35), sticky = "w")

    # Creates the button quiz_button, sets it on top_frame, and sets other properties
    quiz_button = ctk.CTkButton(top_frame, width = 150, height = 40, text = "Take quiz", font = ("Chalkboard SE", 15), text_color = light_beige, fg_color = dark_blue, 
                                bg_color = dark_beige, command = lambda : take_quiz())
    # Sets the position and gives extra space to quiz_button 
    quiz_button.grid(row = 0, column = 1, pady = (15,20), padx = 10)


    # Creates bottom_frame, where 10 vocabulary word groups will appear
    bottom_frame = ctk.CTkFrame(vocabulary, width = 800, height = 600, fg_color = dark_beige)
    # Sets the position and gives extra space to bottom_frame 
    bottom_frame.grid(row = 1, column = 0)
    # Avoids bottom_frame to change its dimensions based on the dimensions of the labels inside it
    bottom_frame.grid_propagate(False)

    # Creates a loop to go over each item in vocabulary_generated, by accessing to them through their index (0-9)
    for i in range(10):
        # Determines the row and column of each vocabulary group, arranging them in 5 rows and 2 columns
        column_n = i % 2
        row_n = i // 2

        # Creates an individual space (frame) for each vocabulary word group
        individual_frame = ctk.CTkFrame(bottom_frame, width = 350, height = 102, fg_color = dark_beige)
        # Sets the position and gives extra space to individual_frame 
        individual_frame.grid(row = row_n, column = column_n, padx = 25, pady = 4)
        # Avoids individual_frame to change its dimensions based on the dimensions of the labels on it
        individual_frame.grid_propagate(False)

        # Three labels are created: one for the vocabulary word and its translation, one for the sentence, and one for the sentence translation

        # 1. Creates the label vocab_translation, setting the place it will go in and other properties
        vocab_translation = ctk.CTkLabel(individual_frame, width = 325, text = f"{vocabulary_generated[i]['vocab_word']} ({vocabulary_generated[i]['translation']})", 
                                         font = ("Chalkboard SE", 17, "bold"), fg_color = dark_beige, text_color = dark_blue, justify = "left", anchor = "w")
        # Sets the position and gives extra space to vocab_translation 
        vocab_translation.grid(row = 0, column = 0, sticky = "w", padx = 10)

        # 2. Creates the label sentence, setting the place it will go in and other properties
        sentence = ctk.CTkLabel(individual_frame, width = 325, text = f"{vocabulary_generated[i]['sentence']}", font = ("Chalkboard SE", 16), fg_color = dark_beige, 
                                text_color = dark_blue, justify = "left", anchor = "w")
        # Sets the position and gives extra space to sentence
        sentence.grid(row = 1, column = 0, sticky = "w", padx = 10, pady = 2)

        # 3. Creates the label sentence_translation, setting the place it will go in and other properties
        sentence_translation = ctk.CTkLabel(individual_frame, width = 325, text = f"({vocabulary_generated[i]['sentence_english']})", font = ("Chalkboard SE", 15), 
                                            fg_color = dark_beige, text_color = dark_blue, justify = "left", anchor = "w")
        # Sets the position and gives extra space to sentence_translation 
        sentence_translation.grid(row = 2, column = 0, sticky = "w", padx = 10, pady = 2)
        # Adjusts the ._label component to add additional space within the label pady, so that descending letters like 'g' are not cut off on the bottom
        sentence_translation._label.configure(pady = 4)


    # The function returns vocabulary: the frame created initially
    return vocabulary