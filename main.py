# File description: This file contains the code that initializes the interface and the methods responsible for changing the frames displayed on the interface.
# Specifically, it divides the base interface into two frames. The left frame contains the menu (the "Home" and "History" buttons), and the right frame consists of a 
# space where the other frames created are displayed.
# All methods in the Window class, except for __init__, are necessary for the navigation between frames.
# Author: Adhamaryz Vargas
# Date: 11/24/2026

# Imports customtkinter to create the GUI and the widgets on it
import customtkinter as ctk
# Imports PIL (the Pillow library) to load images
from PIL import ImageTk, Image
# Imports random to randomly select 5 vocabulary words for the quiz
import random
# Imports the functions defined in the files in the frames and functions folders
from frames import *
from functions import *
# Imports all variables from colors. Each variable contains the hexadecimal code of one of 4 color
from colors import *


# Defines the class Window
class Window:
    # Creates and defines variables that will run right after the code itself is run
    def __init__(self):
        '''
        Sets the structure that the interface will have while open. It creates two frames to designate a space for the menu frame and a base frame for 
        the username, languages, vocabulary, quiz and history frames. It also makes the first frame (self.frame_username) visible, placing it on the self.space frame.
        
        No arguments needed.
        '''

        # Creates self.main_window: the base of the interface
        self.main_window = ctk.CTk()
    
        # Assigns a title to self.main_window
        self.main_window.title("Learn New Vocabulary")

        # Sets the background color of self.main_window
        self.main_window.configure(fg_color = dark_blue)

        # Sets size of self.main_window and sets resizable to False for the width and the height (x, y), so that the dimensions of the window cannot be changed by the user
        self.main_window.geometry("1000x650")
        self.main_window.resizable(False, False)


        # Frame 1 (self.menu): Lets the user go to History and then back to the Home frame
        # Creates the frame self.menu, setting the place it will go in, its dimensions and its background color
        self.menu = ctk.CTkFrame(self.main_window, width = 200, height = 650, fg_color = dark_blue)
        # Specifies in what row and column to place the widget on.
        self.menu.grid(row = 0, column = 0)
        # Avoids self.menu to change its dimensions based on the dimensions of the widgets inside it
        self.menu.grid_propagate(False)

        # Loads the languages_icon.png, assigning it to the variable languages_icon, it resizes its dimensions to 110px x 110px. And Image.Resampling.LANCZOS helps ensure a good quality
        languages_icon = ImageTk.PhotoImage(Image.open("icons/languages_icon.png").resize((110, 110)), Image.Resampling.LANCZOS)

        # Creates the languages_label, setting the place it will go in, its dimensions, the image it will contain and its background color
        languages_label = ctk.CTkLabel(self.menu, width = 50, height = 50, image = languages_icon, fg_color = dark_blue, text = "")
        # Specifies in what row and column to place the widget on, padx sets horizontal space next to the label and pady sets vertical space next to the label
        languages_label.grid(row = 0, column = 0, padx = 30, pady = 19)

        # Loads the home_icon.png, assigning it to the variable home_icon, it resizes its dimensions to 25px x 25px. And Image.Resampling.LANCZOS helps ensure a good quality
        home_icon = ImageTk.PhotoImage(Image.open("icons/home_icon.png").resize((25,25)), Image.Resampling.LANCZOS)

        # Creates home_button, setting the place it will go in, its dimensions, the text it will show, the font name and size, its background color, text color, hover color, and sets the text to be
        # on the left and center of the label. It also sets the command to lambda : self.username_display(), which tells Python to only run the method if the button is clicked.
        home_button = ctk.CTkButton(self.menu, width = 150, height = 40, text = "Home", font = ("Chalkboard SE", 19), fg_color = light_beige, text_color = dark_blue,
                                       command = lambda : self.username_display(), image = home_icon, hover_color = dark_beige, compound = "left", anchor = "center")
        # Adds additional space below the text, so that it looks vertically centered
        home_button._text_label.grid_configure(pady = (0, 4))

        # Specifies in what row and column to place the widget on, padx sets horizontal space next to the label and pady sets vertical space next to the label
        home_button.grid(row = 1, column = 0, padx = 25, pady = 18)

        # Loads the history_icon.png, assigning it to the variable history_icon, it resizes its dimensions to 25px x 25px. And Image.Resampling.LANCZOS helps ensure a good quality
        history_icon = ImageTk.PhotoImage(Image.open("icons/history_icon.png").resize((25,25)), Image.Resampling.LANCZOS)

        # Creates history_button, setting the place it will go in, its dimensions, the text it will show, the font name and size, its background color, text color, hover color, and sets the text to be
        # on the left and center of the label. It also sets the command to lambda : self.username_display(), which tells Python to only run the method if the button is clicked.
        history_button = ctk.CTkButton(self.menu, width = 150, height = 40, text = "History", font = ("Chalkboard SE", 19), fg_color = light_beige, text_color = dark_blue,
                                       command = lambda : self.history(), image = history_icon, hover_color = dark_beige, compound = "left", anchor = "center")
        # Adds additional space below the text, so that it looks vertically centered
        history_button._text_label.grid_configure(pady = (0, 4))

        # Specifies in what row and column to place the widget on, padx sets horizontal space next to the label and pady sets vertical space next to the label
        history_button.grid(row = 2, column = 0, padx = 25)

        
        # Frame 2 (self.space): Space for the languages, vocabulary, quiz and history frames to be displayed on
        # Create the frame self.space, setting the place it will go in, its dimensions and its background color
        self.space = ctk.CTkFrame(self.main_window, width = 800, height = 650, fg_color = dark_beige)
        self.space.grid(row = 0, column = 1)
        # .grid_propagate avoids the frame self.space to changed its size based on the dimensions of the widgets put on it
        self.space.grid_propagate(False)

        # Opens the initial frame shown in the interface, using the method username_frame(), from the folder frames
        self.frame_username = username_frame(self.space, self.to_language)
        # Makes self.frame_username visible
        self.frame_username.grid()

        # Allows self.main_window to stay open while not closed
        self.main_window.mainloop()


    # The following methods are all methods necessary to change the frames:
    # The frames sequence in simple terms is: 
    #   username, languages, topic, vocabulary, quiz (1-5) and score
    #   And history to username and/or username to history

    # Creates method to_language
    def to_language(self, username):
        '''
        Saves the username entered by the user, removes self.frame_username, and creates and displays self.frame_lang.

        Argument: 
            username: The username submitted by the user
        '''

        # Sets the variable self.username to the username written and submitted by the user  
        self.username = username

        # Hides frame_username
        self.frame_username.grid_remove()

        # Creates and shows self.frame_lang
        self.frame_lang = languages_frame(self.space, self.language_selected)
        self.frame_lang.grid()

    
    # Creates and defines the method language_selected()
    def language_selected(self, language):
        '''
        Saves the language selected by the user, removes self.frame_lang (the current frame), and creates and shows self.frame_topics.
        
        Argument: 
            language: The language selected by the user.
        '''

        # Sets the variable self.language to the language selected by the user
        self.language = language

        # Hides frame_lang
        self.frame_lang.grid_remove()

        # Creates and shows self.frame_topics
        self.frame_topics = topics_frame(self.space, self.topic_selected)
        self.frame_topics.grid()


    # Creates and defines the method topic_selected()
    def topic_selected(self, topic):
        '''
        Saves the topic selected by the user, removes self.frame_topics (the current frame), and shows self.frame_vocab.
        It also generates the vocabulary word groups using the function gemini_vocab().
        
        Argument: 
            topic: The topic selected by the user.
        '''

        # Sets the variable self.topic to the topic selected by the user
        self.topic = topic

        # Hides frame_topics
        self.frame_topics.grid_remove()

        self.vocabulary_generated = gemini_vocab(self.language, self.topic)

        # Creates and shows self.frame_vocab
        self.frame_vocab = vocabulary_frame(self.space, self.vocabulary_generated, self.take_quiz)
        self.frame_vocab.grid()


    # Creates and defines the method take_quiz()
    def take_quiz(self):
        '''
        Removes self.frame_vocab (the current frame), and shows self.frame_quiz1. It generates 5 random vocabulary words,
        creates the variable self.total_points to save the score of the user across the quiz frames, and initializes self.correct_answers.
        No arguments needed.
        '''
        # Using random, it generates 5 random vocabulary words, to take the quiz on them
        self.random_vocab = random.sample(self.vocabulary_generated, 5)

        # Creates the variable self.total_points to save the score of the user across the quiz questions
        self.total_points = 0

        # Hides frame_vocab
        self.frame_vocab.grid_remove()

        # Initializes self.correct_answers
        self.correct_answers = []

        # Stores the return values in different variables        
        self.frame_quiz1, correct_answer = question1_frame(self.space, self.random_vocab, self.wrong1, self.right1)

        # Appends correct_answer to the list correct_answers
        self.correct_answers.append(correct_answer)

        # Shows self.frame_quiz1
        self.frame_quiz1.grid()


    # Creates method wrong1
    def wrong1(self):
        '''
        Removes self.frame_quiz1 (the current frame), shows self.frame_quiz2, and appends correct_answer.
        No arguments needed.
        '''
        # Hides frame_quiz1
        self.frame_quiz1.grid_remove()

        # Stores the return values in different variables        
        self.frame_quiz2, correct_answer = question2_frame(self.space, self.random_vocab, self.wrong2, self.right2, self.language)
        
        # Appends correct_answer to the list correct_answers
        self.correct_answers.append(correct_answer)

        # Shows self.frame_quiz2
        self.frame_quiz2.grid()
        

    # Creates method right1
    def right1(self):
        '''
        Adds a point to self.total_points, hides self.frame_quiz1 (the current frame), shows self.frame_quiz2, and appends correct_answer.
        No arguments needed.
        '''
        # Adds a point to self.total_points
        self.total_points += 1

        # Hides frame_quiz1
        self.frame_quiz1.grid_remove()

        # Stores the return values in different variables        
        self.frame_quiz2, correct_answer = question2_frame(self.space, self.random_vocab, self.wrong2, self.right2, self.language)
        
        # Appends correct_answer to the list correct_answers
        self.correct_answers.append(correct_answer)

        # Shows self.frame_quiz2
        self.frame_quiz2.grid()


    # Creates method wrong2
    def wrong2(self):
        '''
        Removes self.frame_quiz2 (the current frame), shows self.frame_quiz3, and appends correct_answer.
        No arguments needed.
        '''
        # Hides frame_quiz2
        self.frame_quiz2.grid_remove()

        # Stores the return values in different variables        
        self.frame_quiz3, correct_answer = question3_frame(self.space, self.random_vocab, self.wrong3, self.right3, self.language)
                
        # Appends correct_answer to the list correct_answers
        self.correct_answers.append(correct_answer)

        # Shows self.frame_quiz3
        self.frame_quiz3.grid()

    # Creates method right2
    def right2(self):
        '''
        Adds a point to self.total_points, hides self.frame_quiz2 (the current frame), shows self.frame_quiz3, and appends correct_answer.
        No arguments needed.
        '''

        # Adds a point to self.total_points
        self.total_points += 1

        # Hides frame_quiz2
        self.frame_quiz2.grid_remove()


        # Stores the return values in different variables        
        self.frame_quiz3, correct_answer = question3_frame(self.space, self.random_vocab, self.wrong3, self.right3, self.language)
                
        # Appends correct_answer to the list correct_answers
        self.correct_answers.append(correct_answer)

        # Shows self.frame_quiz3
        self.frame_quiz3.grid()


    # Creates method wrong3
    def wrong3(self):
        '''
        Removes self.frame_quiz3 (the current frame), shows self.frame_quiz4, and appends correct_answer.
        No arguments needed.
        '''

        # Hides frame_quiz3
        self.frame_quiz3.grid_remove()

        # Stores the return values in different variables        
        self.frame_quiz4, correct_answer = question4_frame(self.space, self.random_vocab, self.wrong4, self.right4)

        # Appends correct_answer to the list correct_answers
        self.correct_answers.append(correct_answer)  

        # Shows self.frame_quiz4
        self.frame_quiz4.grid()

    # Creates method right3
    def right3(self):
        '''
        Adds a point to self.total_points, hides self.frame_quiz3 (the current frame), shows self.frame_quiz4, and appends correct_answer.
        No arguments needed.
        '''

        # Adds a point to self.total_points
        self.total_points += 1

        # Hides frame_quiz3
        self.frame_quiz3.grid_remove()

        # Stores the return values in different variables        
        self.frame_quiz4, correct_answer = question4_frame(self.space, self.random_vocab, self.wrong4, self.right4)

        # Appends correct_answer to the list correct_answers
        self.correct_answers.append(correct_answer)  

        # Shows self.frame_quiz4
        self.frame_quiz4.grid()

    
    # Creates method wrong4
    def wrong4(self):
        '''
        Removes self.frame_quiz4 (the current frame), shows self.frame_quiz5, and appends correct_answer.
        No arguments needed.
        '''

        # Hides frame_quiz4
        self.frame_quiz4.grid_remove()

        # Stores the return values in different variables        
        self.frame_quiz5, correct_answer = question5_frame(self.space, self.random_vocab, self.wrong5, self.right5)
        
        # Appends correct_answer to the list correct_answers
        self.correct_answers.append(correct_answer) 

        # Shows self.frame_quiz5
        self.frame_quiz5.grid()

    # Creates method right4
    def right4(self):
        '''
        Adds a point to self.total_points, hides self.frame_quiz4 (the current frame), shows self.frame_quiz5, and appends correct_answer.
        No arguments needed.
        '''

        # Adds a point to self.total_points
        self.total_points += 1

        # Hides frame_quiz4
        self.frame_quiz4.grid_remove()

        # Stores the return values in different variables        
        self.frame_quiz5, correct_answer = question5_frame(self.space, self.random_vocab, self.wrong5, self.right5)
        
        # Appends correct_answer to the list correct_answers
        self.correct_answers.append(correct_answer) 

        # Shows self.frame_quiz5
        self.frame_quiz5.grid()


    # Creates method wrong5
    def wrong5(self):
        '''
        Removes self.frame_quiz5 (the current frame), shows self.frame_score.
        No arguments needed.
        '''

        # Hides frame_quiz5
        self.frame_quiz5.grid_remove()

        # Creates and shows the frame_score
        self.frame_score = score_frame(self.space, self.username, self.total_points, self.vocabulary_generated, self.language, self.topic, self.correct_answers)
        self.frame_score.grid()

    # Creates method right5
    def right5(self):
        '''
        Adds a point to self.total_points, removes self.frame_quiz5 (the current frame), creates and shows self.frame_score.
        No arguments needed.
        '''

        # Adds a point to self.total_points
        self.total_points += 1

        # Hides frame_quiz5
        self.frame_quiz5.grid_remove()

        # Creates and shows the frame_score
        self.frame_score = score_frame(self.space, self.username, self.total_points, self.vocabulary_generated, self.language, self.topic, self.correct_answers)
        self.frame_score.grid()


    # Creates method history
    def history(self):
        '''
        Shows self.frame_history by overlapping the frame over the frame already shown in self.space.
        No arguments needed.
        '''

        # Creates frame_history
        self.frame_history = history_frame(self.space)

        # Sets the coordinates where self.frame_history has to be placed on
        # relwidth and relheight ensure that self.frame_history fills the dimensions of self.space.
        self.frame_history.place(x = 0, y = 0, relwidth = 1, relheight = 1)

        # Makes self.frame_history overlap the frame behind it
        self.frame_history.tkraise()


    # Creates method username_display
    def username_display(self):
        '''
        Shows self.frame_username by overlapping the frame over the frame already shown in self.space.
        No arguments needed.
        '''

        # Sets the coordinates where self.frame_username has to be placed
        # relwidth and relheight ensure that self.frame_username fills the dimensions of self.space.
        self.frame_username.place(x = 0, y = 0, relwidth = 1, relheight = 1)

        # Makes self.frame_username overlap the frame behind it
        self.frame_username.tkraise()
        

# Runs the Window class
Window()