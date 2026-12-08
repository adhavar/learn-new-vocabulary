# Learn New Vocabulary

## Project Objective
This graphical user interface (GUI) is designed to help users learn new vocabulary in a language and topic of their choice by using the Gemini API to generate vocabulary words, translations, and example sentences, as well as a quiz to evaluate users' knowledge. The choices, vocabulary, and score from each session are saved in an SQLite database.

## Recording
https://github.com/user-attachments/assets/e29a4065-01dc-48d7-9411-d604f4f478aa


## Project structure
```
learn-new-vocabulary
├──frames
│   ├──__init__.py
│   ├──history_frame.py
│   ├──languages_frame.py
│   ├──quiz_frame.py
│   ├──score_frame.py
│   ├──topics_frame.py
│   ├──username_frame.py
│   └──vocabulary_frame.py
├──functions
│   ├──__init__.py
│   ├──quiz_functions.py
│   └──vocabulary_functions.py
├──icons
│   ├──history_icon.png
│   ├──home_icon.png
│   └──languages_icon.png
├──colors.py
├──main.py
├──README.md
└──.gitignore
```

<sup> This structure was generated using the VS Code extension: Project Structure Extractor. </sup>

The sequence of the frames is: Username -> Languages -> Topics -> Vocabulary -> Quiz -> Score. 

Users can also access the History frame to review their previous vocabulary and quiz results, and then go back to the first frame: Username.
