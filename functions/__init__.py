# File description: The __init__.py file imports all functions from the folder "functions". 
# It allows shorter import statements in the main.py file and other files on this repository.
# Author: Adhamaryz Vargas
# Date: 12/01/2026

# From each file in the folder functions, Python imports the functions that each file contains
from .vocabulary_functions import vocab_words, gemini_vocab
from .quiz_functions import question1_gemini, question2_gemini, question3_gemini, question4_gemini, question5_gemini