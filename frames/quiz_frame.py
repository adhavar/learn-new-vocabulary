# File description: This file contains the code for five question_frame functions, each of which creates a frame for one quiz question.
# Author: Adhamaryz Vargas
# Date: 11/24/2026

# Imports customtkinter to create the GUI and the widgets on it
import customtkinter as ctk
# Imports all the functions from the "functions" folder
from functions import *
# Imports all variables from colors. Each variable contains the hexadecimal code of 4 colors
from colors import *

# Creates function question1_frame
def question1_frame(frame, random_vocab, wrong1, right1):
    '''
    Generates the frame that displays the first quiz question.

    Arguments:
        frame: The frame where question1_frame generated will be placed.
        random_vocab: Variable that contains five randomly selected vocabulary dictionaries.
        wrong1: The wrong1() method from main.py, called when the user selects an incorrect answer.
        right1: The right1() method from main.py, called when the user selects a correct answer.
    '''

    # Uses the function question1_gemini() to generate the wrong alternatives
    response_list = question1_gemini(random_vocab)

    # Creates the frame question1_frame, and places it on the argument frame of the function
    question1_frame = ctk.CTkFrame(frame, width = 800, height = 650, fg_color = dark_beige)

    # Creates the label presentation and shows it using .grid()
    presentation = ctk.CTkLabel(question1_frame, width = 800, height = 50, font = ("Chalkboard SE", 20), fg_color = dark_beige, text_color = dark_blue,
                                text = "For the quiz section, you will answer 5 questions. Your results will be shown after you are done.", wraplength = 500) 
    presentation.grid(row = 0, column = 0, pady = (100, 40))

    
    # Creates the label question1 and shows it using .grid()
    question1 = ctk.CTkLabel(question1_frame, width = 800, height = 50, text = "1. Choose the right translation of the following word:", font = ("Chalkboard SE", 20), 
                             fg_color = dark_beige, text_color = dark_blue) 
    question1.grid(row = 1, column = 0)

    # Creates the label question1_word and shows it using .grid()
    question1_word = ctk.CTkLabel(question1_frame, width = 800, height = 50, fg_color = dark_beige, text_color = dark_blue, text = random_vocab[0]['vocab_word'], 
                                  font = ("Chalkboard SE", 20)) 
    question1_word.grid(row = 2, column = 0, pady = (0, 5))

    # Creates the button questions1_options1 and shows it using .grid()
    questions1_options1 = ctk.CTkButton(question1_frame, width = 300, height = 50, fg_color = dark_blue, text_color = light_beige, text = response_list[0], 
                                        command = lambda : wrong1(), font = ("Chalkboard SE", 18)) 
    questions1_options1.grid(row = 3, column = 0, pady = 5)

    # Creates the button questions1_options2 and shows it using .grid()
    questions1_options2 = ctk.CTkButton(question1_frame, width = 300, height = 50, fg_color = dark_blue, text_color = light_beige, text = response_list[1], 
                                        command = lambda : wrong1(), font = ("Chalkboard SE", 18))
    questions1_options2.grid(row = 4, column = 0, pady = 5)

    # Creates the button questions1_options3 and shows it using .grid()
    questions1_options3 = ctk.CTkButton(question1_frame, width = 300, height = 50, fg_color = dark_blue, text_color = light_beige, text = random_vocab[0]["translation"], 
                                        command = lambda : right1(), font = ("Chalkboard SE", 18))
    questions1_options3.grid(row = 5, column = 0, pady = 5)


    # Creates extra_space: The label was created to avoid "invisible space" under the options. 
    # The "invisible space" problem appeared after I allowed the language frame to overlap the history frame
    extra_space = ctk.CTkLabel(question1_frame, width = 400, height = 400, fg_color = dark_beige, text = "", font = ("Chalkboard SE", 18))
    # Sets the position and gives extra space (pady = 5) to the label extra_space
    extra_space.grid(row = 6, column = 0, pady = 5)


    # Saves the correct answer for question1 
    correct_answer = random_vocab[0]["translation"]


    # The function returns question1_frame: the frame created initially
    return question1_frame, correct_answer



# Creates function question2_frame
def question2_frame(frame, random_vocab, wrong2, right2, language):
    '''
    Generates the frame that displays the second quiz question.

    Arguments:
        frame: The frame where question2_frame generated will be placed.
        random_vocab: Variable that contains five randomly selected vocabulary dictionaries.
        wrong2: The wrong2() method from main.py, called when the user selects an incorrect answer.
        right2: The right2() method from main.py, called when the user selects a correct answer.
        language: The language selected by the user.
    '''

    # Uses the function question2_gemini() to generate the sentence and the wrong alternatives
    response_list = question2_gemini(random_vocab, language)

    # Creates the frame question2_frame, and places it on the argument frame of the function
    question2_frame = ctk.CTkFrame(frame, width = 800, height = 650, fg_color = dark_beige)

    # Creates the label question2 and shows it using .grid()
    question2 = ctk.CTkLabel(question2_frame, width = 800, height = 50, font = ("Chalkboard SE", 20), fg_color = dark_beige, text_color = dark_blue,
                            text = "2. Choose the word that completes the sentence correctly:",)
    question2.grid(row = 0, column = 0, pady = (120, 0))

    # Creates the label question2_word and shows it using .grid()
    question2_word = ctk.CTkLabel(question2_frame, width = 800, height = 50, fg_color = dark_beige, text_color = dark_blue, text = response_list[0], 
                                  font = ("Chalkboard SE", 20), wraplength = 400)
    question2_word.grid(row = 1, column = 0, pady = 5)


    # Creates the button questions2_options1 and shows it using .grid()
    questions2_options1 = ctk.CTkButton(question2_frame, width = 400, height = 50, fg_color = dark_blue, text_color = light_beige, text = response_list[1], 
                                        command = lambda : wrong2(), font = ("Chalkboard SE", 18))
    questions2_options1.grid(row = 2, column = 0, pady = 5)

    # Creates the button questions2_options2 and shows it using .grid()
    questions2_options2 = ctk.CTkButton(question2_frame, width = 400, height = 50, fg_color = dark_blue, text_color = light_beige, text = random_vocab[1]["vocab_word"], 
                                        command = lambda : right2(), font = ("Chalkboard SE", 18))
    questions2_options2.grid(row = 3, column = 0, pady = 5)
    
    # Creates the button questions2_options3 and shows it using .grid()
    questions2_options3 = ctk.CTkButton(question2_frame, width = 400, height = 50, fg_color = dark_blue, text_color = light_beige, text = response_list[2], 
                                        command = lambda : wrong2(), font = ("Chalkboard SE", 18))
    questions2_options3.grid(row = 4, column = 0, pady = 5)


    # Creates extra_space: The label was created to avoid "invisible space" under the options
    extra_space = ctk.CTkLabel(question2_frame, width = 400, height = 400, fg_color = dark_beige, text = "", font = ("Chalkboard SE", 18))
    extra_space.grid(row = 5, column = 0, pady = 5)


    # Saves the correct answer for question2 
    correct_answer = random_vocab[1]["vocab_word"]

    
    # The function returns question2_frame: the frame created initially
    return question2_frame, correct_answer



# Creates function question3_frame
def question3_frame(frame, random_vocab, wrong3, right3, language):
    '''
    Generates the frame that displays the third quiz question.

    Arguments:
        frame: The frame where question3_frame generated will be placed.
        random_vocab: Variable that contains five randomly selected vocabulary dictionaries.
        wrong3: The wrong3() method from main.py, called when the user selects an incorrect answer.
        right3: The right3() method from main.py, called when the user selects a correct answer.
        language: The language selected by the user.
    '''

    # Uses the function question3_gemini() to generate the meaning and the wrong alternatives
    response_list = question3_gemini(random_vocab, language)

    # Creates the frame question3_frame, and places it on the argument frame of the function
    question3_frame = ctk.CTkFrame(frame, width = 800, height = 650, fg_color = dark_beige)

    # Creates the label question3 and shows it using .grid()
    question3 = ctk.CTkLabel(question3_frame, width = 600, height = 50, fg_color = dark_beige, text_color = dark_blue, font = ("Chalkboard SE", 20),
                            text = "3. Which word does the definition describe?")
    question3.grid(row = 0, column = 0, pady = (120, 0))

    # Creates the label question3_meaning and shows it using .grid()
    question3_meaning = ctk.CTkLabel(question3_frame, width = 800, height = 50, fg_color = dark_beige, text_color = dark_blue, text = response_list[0], 
                                    font = ("Chalkboard SE", 20), wraplength = 500)
    question3_meaning.grid(row = 1, column = 0, pady = 10)

    # Creates the button questions3_options1 and shows it using .grid()
    questions3_options1 = ctk.CTkButton(question3_frame, width = 400, height = 50, fg_color = dark_blue, text_color = light_beige, text = response_list[1], 
                                        command = lambda : wrong3(), font = ("Chalkboard SE", 18))
    questions3_options1.grid(row = 2, column = 0, pady = 5)

    # Creates the button questions3_options2 and shows it using .grid()
    questions3_options2 = ctk.CTkButton(question3_frame, width = 400, height = 50, fg_color = dark_blue, text_color = light_beige, text = random_vocab[2]["vocab_word"], 
                                        command = lambda : right3(), font = ("Chalkboard SE", 18))
    questions3_options2.grid(row = 3, column = 0, pady = 5)

    # Creates the button questions3_options3 and shows it using .grid()
    questions3_options3 = ctk.CTkButton(question3_frame, width = 400, height = 50, fg_color = dark_blue, text_color = light_beige, text = response_list[2], 
                                        command = lambda : wrong3(), font = ("Chalkboard SE", 18))
    questions3_options3.grid(row = 4, column = 0, pady = 5)

    extra_space = ctk.CTkLabel(question3_frame, width = 400, height = 400, fg_color = dark_beige, text = "", font = ("Chalkboard SE", 18))
    extra_space.grid(row = 5, column = 0, pady = 5)


    # Saves the correct answer for question3
    correct_answer = random_vocab[2]["vocab_word"]


    # The function returns question3_frame: the frame created initially
    return question3_frame, correct_answer



# Creates function question4_frame
def question4_frame(frame, random_vocab, wrong4, right4):
    '''
    Generates the frame that displays the fourth quiz question.

    Arguments:
        frame: The frame where question4_frame generated will be placed.
        random_vocab: Variable that contains five randomly selected vocabulary dictionaries.
        wrong4: The wrong4() method from main.py, called when the user selects an incorrect answer.
        right4: The right4() method from main.py, called when the user selects a correct answer.
    '''

    # Uses the function question4_gemini() to generate the synonym and the wrong alternatives
    response_list = question4_gemini(random_vocab)

    # Creates the frame question4_frame, and places it on the argument frame of the function
    question4_frame = ctk.CTkFrame(frame, width = 800, height = 650, fg_color = dark_beige)

    # Creates the label question4 and shows it using .grid()
    question4 = ctk.CTkLabel(question4_frame, width = 600, height = 50, fg_color = dark_beige, text_color = dark_blue, font = ("Chalkboard SE", 20),
                            text = "4. Select the correct synonym for the word:")
    question4.grid(row = 0, column = 0, pady = (120, 0))

    # Creates the label question4_word and shows it using .grid()
    question4_word = ctk.CTkLabel(question4_frame, width = 800, height = 50, fg_color = dark_beige, text_color = dark_blue, text = random_vocab[3]["vocab_word"], 
                                    font = ("Chalkboard SE", 20), wraplength = 400)
    question4_word.grid(row = 1, column = 0, pady = 10)

    # Creates the button questions4_options1 and shows it using .grid()
    questions4_options1 = ctk.CTkButton(question4_frame, width = 400, height = 50, fg_color = dark_blue, text_color = light_beige, text = response_list[1], 
                                        command = lambda : wrong4(), font = ("Chalkboard SE", 18))
    questions4_options1.grid(row = 2, column = 0, pady = 5)

    # Creates the button questions4_options2 and shows it using .grid()
    questions4_options2 = ctk.CTkButton(question4_frame, width = 400, height = 50, fg_color = dark_blue, text_color = light_beige, text = response_list[2], 
                                        command = lambda : wrong4(), font = ("Chalkboard SE", 18))
    questions4_options2.grid(row = 3, column = 0, pady = 5)

    # Creates the button questions4_options3 and shows it using .grid()
    questions4_options3 = ctk.CTkButton(question4_frame, width = 400, height = 50, fg_color = dark_blue, text_color = light_beige, text = response_list[0], 
                                        command = lambda : right4(), font = ("Chalkboard SE", 18))
    questions4_options3.grid(row = 4, column = 0, pady = 5)


    # Creates extra_space: The label was created to avoid "invisible space" under the options
    extra_space = ctk.CTkLabel(question4_frame, width = 400, height = 400, fg_color = dark_beige, text = "", font = ("Chalkboard SE", 18))
    extra_space.grid(row = 5, column = 0, pady = 5)


    # Saves the correct answer for question4
    correct_answer = response_list[0]


    # The function returns question4_frame: the frame created initially
    return question4_frame, correct_answer




# Creates function question5_frame
def question5_frame(frame, random_vocab, wrong5, right5):
    '''
    Generates the frame that displays the fifth quiz question.

    Arguments:
        frame: The frame where question5_frame generated will be placed.
        random_vocab: Variable that contains five randomly selected vocabulary dictionaries.
        wrong5: The wrong5() method from main.py, called when the user selects an incorrect answer.
        right5: The right5() method from main.py, called when the user selects a correct answer.
    '''

    # Uses the function question5_gemini() to generate the wrong translations
    response_list = question5_gemini(random_vocab)

    # Creates the frame question5_frame, and places it on the argument frame of the function
    question5_frame = ctk.CTkFrame(frame, width = 800, height = 650, fg_color = dark_beige)

    # Creates the label question5 and shows it using .grid()
    question5 = ctk.CTkLabel(question5_frame, width = 600, height = 50, fg_color = dark_beige, text_color = dark_blue, font = ("Chalkboard SE", 20),
                            text = "5. What is the correct English translation of:")
    question5.grid(row = 0, column = 0, pady = (120, 0))

    # Creates the label question5_word and shows it using .grid()
    question5_word = ctk.CTkLabel(question5_frame, width = 800, height = 50, fg_color = dark_beige, text_color = dark_blue, text = random_vocab[4]['vocab_word'], 
                                    font = ("Chalkboard SE", 20), wraplength = 400)
    question5_word.grid(row = 1, column = 0, pady = 10)

    # Creates the button questions5_options1 and shows it using .grid()
    questions5_options1 = ctk.CTkButton(question5_frame, width = 400, height = 50, fg_color = dark_blue, text_color = light_beige, text = response_list[0],
                                        command = lambda : wrong5(), font = ("Chalkboard SE", 18))
    questions5_options1.grid(row = 2, column = 0, pady = 5)

    # Creates the button questions5_options2 and shows it using .grid()
    questions5_options2 = ctk.CTkButton(question5_frame, width = 400, height = 50, fg_color = dark_blue, text_color = light_beige, text = response_list[1],
                                        command = lambda : wrong5(), font = ("Chalkboard SE", 18))
    questions5_options2.grid(row = 3, column = 0, pady = 5)

    # Creates the button questions5_options3 and shows it using .grid()
    questions5_options3 = ctk.CTkButton(question5_frame, width = 400, height = 50, fg_color = dark_blue, text_color = light_beige, text = random_vocab[4]['translation'],
                                        command = lambda : right5(), font = ("Chalkboard SE", 18))
    questions5_options3.grid(row = 4, column = 0, pady = 5)


    # Creates extra_space: The label was created to avoid "invisible space" under the options
    extra_space = ctk.CTkLabel(question5_frame, width = 400, height = 400, fg_color = dark_beige, text = "", font = ("Chalkboard SE", 18))
    extra_space.grid(row = 5, column = 0, pady = 5)


    # Saves the correct answer for question5
    correct_answer = random_vocab[4]["translation"]


    # The function returns question5_frame: the frame created initially
    return question5_frame, correct_answer