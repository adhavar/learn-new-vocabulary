# File description: The __init__.py file imports all functions from the folder "frames".
# It allows shorter import statements in the main.py file and other files on this repository.
# Author: Adhamaryz Vargas
# Date: 12/01/2026

# From each file in the folder frames, Python imports the functions that each file contains
from .username_frame import username_frame
from .languages_frame import languages_frame
from .topics_frame import topics_frame
from .vocabulary_frame import vocabulary_frame
from .quiz_frame import question1_frame, question2_frame, question3_frame, question4_frame, question5_frame
from .score_frame import score_frame
from .history_frame import history_frame