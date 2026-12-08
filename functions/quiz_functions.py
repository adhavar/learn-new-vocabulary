# File description: This file contains 5 functions, one for each question in the quiz.
# Author: Adhamaryz Vargas
# Date: 11/24/2026

# Import dotenv to access the API key saved in an .env file
from dotenv import load_dotenv
# Imports libraries necessary to use the Gemini API
from google import genai
from google.genai import types
# Imports json to parse Gemini's responses
import json


# Loads the API key saved in an .env file
load_dotenv()
client = genai.Client()

# Creates and defines the function question1_gemini()
def question1_gemini(random_vocab):
    '''
    Generates two incorrect English translations for the first vocabulary word in random_vocab.

    Argument:
        random_vocab: A list containing the vocabulary words and their information.
    '''

    # Initializes response_list, the variable that the function will return
    response_list = []

    # Saves a list of models that can be used if a model doesn't work because of a server overload or usage limits
    models = ["gemini-3.5-flash-lite", "gemini-2.5-flash-lite", "gemini-2.5-flash", "gemini-2.0-flash", "gemini-3.1-flash-lite", "gemini-3.1-flash-lite-preview"]

    # The for loop goes over each model in models, if the first or current model doesn't work
    for model in models:
        try:
            # Using the Gemini API, Gemini is asked to generate two wrong translations for the first word in random_vocab
            response = client.models.generate_content(model = model, contents = f"Generate two wrong translations for {random_vocab[0]['vocab_word']} in English, which are not close to the actual word.", 
                # Using json, types.GenerateContentConfig includes the specifications of how to generate and save the response
                config = types.GenerateContentConfig(response_mime_type = "application/json",
                    # response_schema specifies the fields Gemini should return.
                    response_schema = {
                        "type": "OBJECT",
                        # Specifies the values that can be returned
                        "properties": {
                            "wrong_option1": {"type": "STRING"},
                            "wrong_option2": {"type": "STRING"}
                        },
                        # Specifies the values that need to be returned
                        "required": ["wrong_option1", "wrong_option2"]
                    },
                    # These are additional instructions given to Gemini, to ensure the responses are correct
                    # For example, I provide an example of correct wrong words, because Gemini sometimes misunderstood what I asked for, and returned similar words.
                    system_instruction = "Only generate the words asked for. Use proper spelling and all required accent marks. Capitalize only the first letter of each word. Do not generate words that have spaces in between, like por favor. " \
                    "No markdown formatting. Do not generate similar words. For example, for 'días', 'tarde' and 'noche' are too close. 'casa' and 'botella' are not.")
                )

            # Parses the json response and returns a dictionary
            response = json.loads(response.text)

            # By using the keys specified with json, each wrong option generated is appended to response_list
            response_list.append(response["wrong_option1"])
            response_list.append(response["wrong_option2"])

            # If there is an error, the function continues to the next model
            return response_list

        # If there is an error, the function continues to the next model
        except:
            continue


# Creates and defines the function question2_gemini()
def question2_gemini(random_vocab, language):
    '''
    Generates a sentence with the second word in random_vocab and two wrong options.

    Arguments:
        random_vocab: A list containing the vocabulary words and their information.
        language: The language selected by the user.
    '''

    # Initializes response_list, the variable that the function will return
    response_list = []

    # Saves a list of models that can be used if a model doesn't work because of a server overload or usage limits
    models = ["gemini-3.5-flash-lite", "gemini-2.5-flash-lite", "gemini-2.5-flash", "gemini-2.0-flash", "gemini-3.1-flash-lite", "gemini-3.1-flash-lite-preview"]

    # The for loop goes over each model in models, if the first or current model doesn't work
    for model in models:
        try:
            # Using the Gemini API, Gemini is asked to generate a sentence with the second word, in random_vocab in the language selected by the user, and to generate two wrong matches for the sentence generated
            response = client.models.generate_content(model = model, contents = f"Generate a short sentence in {language} that uses the vocabulary word: {random_vocab[1]['vocab_word']}. Generate two incorrect {language} words as answer options to complete the sentence.",
                # Using json, types.GenerateContentConfig includes the specifications of how to generate and save the response
                config = types.GenerateContentConfig(response_mime_type = "application/json",
                    # response_schema specifies the fields Gemini should return.
                    response_schema = {
                        "type": "OBJECT",
                        # Specifies the values that can be returned
                        "properties": {
                            "sentence": {"type": "STRING"},
                            "wrong_option1": {"type": "STRING"},
                            "wrong_option2": {"type": "STRING"} 
                        },
                        # Specifies the values that need to be returned
                        "required": ["sentence", "wrong_option1", "wrong_option2"]
                    },
                    # These are additional instructions given to Gemini, to ensure the responses are correct
                    system_instruction = f"Only generate the words asked for. Use proper spelling and all required accent marks. Capitalize only the first letter of each word. No markdown formatting. " \
                    "In the sentence, where the vocabulary word (the one after ':') would go, put _____. Use approximately 8 words for the sentence. Do not use romanization or Latin characters to represent " \
                    "words or sentences in languages that use non-Latin writing systems.")
                )

            # Parses the json response and returns a dictionary
            response = json.loads(response.text)

            # By using the keys specified with json, each wrong option generated is appended to response_list
            response_list.append(response["sentence"])
            response_list.append(response["wrong_option1"])
            response_list.append(response["wrong_option2"])

            # If there is an error, the function continues to the next model
            return response_list

        # If there is an error, the function continues to the next model
        except:
            continue


# Creates and defines the function question3_gemini()
def question3_gemini(random_vocab, language):
    '''
    Generates a meaning with the third word in random_vocab and two wrong answer options for the meaning generated.

    Arguments:
        random_vocab: A list containing the vocabulary words and their information.
        language: The language selected by the user.
    '''

    # Initializes response_list, the variable that the function will return
    response_list = []

    # Saves a list of models that can be used if a model doesn't work because of a server overload or usage limits
    models = ["gemini-3.5-flash-lite", "gemini-2.5-flash-lite", "gemini-2.5-flash", "gemini-2.0-flash", "gemini-3.1-flash-lite", "gemini-3.1-flash-lite-preview"]

    # The for loop goes over each model in models, if the first or current model doesn't work
    for model in models:
        try:
            # Using the Gemini API, Gemini is asked to generate the meaning of the third word in random_vocab, in the language selected by the user, and to generate two wrong matches for the meaning generated
            response = client.models.generate_content(model = model, 
                contents = f"In English, generate the meaning of the word {random_vocab[2]['vocab_word']}. And in {language} generate two wrong options, which should not be related to the actual meaning of the vocabulary word.", 
                # Using json, types.GenerateContentConfig includes the specifications of how to generate and save the response
                config = types.GenerateContentConfig(response_mime_type = "application/json",
                    # response_schema specifies the fields Gemini should return.
                    response_schema = {
                        "type": "OBJECT",
                        # Specifies the values that can be returned
                        "properties": {
                            "meaning": {"type": "STRING"},
                            "wrong_option1": {"type": "STRING"},
                            "wrong_option2": {"type": "STRING"} 
                        },
                        # Specifies the values that need to be returned
                        "required": ["meaning", "wrong_option1", "wrong_option2"]
                    },
                    # These are additional instructions given to Gemini, to ensure the responses are correct
                    system_instruction = "Only generate the words asked for. Use proper spelling and all required accent marks. End 'meaning' with a dot. Capitalize only the first letter of each word. No markdown formatting. " \
                                        "The meaning has to explain or describe the word. The wrong words have to be single words. Do not use romanization or Latin characters to represent words or sentences in languages that use non-Latin writing systems.")
            )

            # Parses the json response and returns a dictionary
            response = json.loads(response.text)

            # By using the keys specified with json, each wrong option generated is appended to response_list
            response_list.append(response["meaning"])
            response_list.append(response["wrong_option1"])
            response_list.append(response["wrong_option2"])

            # If there is an error, the function continues to the next model
            return response_list

        # If there is an error, the function continues to the next model
        except:
            continue


# Creates and defines the function question4_gemini()
def question4_gemini(random_vocab):
    '''
    Generates a synonym for the fourth word in random_vocab and two wrong answer options.

    Argument:
        random_vocab: A list containing the vocabulary words and their information.
    '''

    # Initializes response_list, the variable that the function will return
    response_list = []

    # Saves a list of models that can be used if a model doesn't work because of a server overload or usage limits
    models = ["gemini-3.5-flash-lite", "gemini-2.5-flash-lite", "gemini-2.5-flash", "gemini-2.0-flash", "gemini-3.1-flash-lite", "gemini-3.1-flash-lite-preview"]

    # The for loop goes over each model in models, if the first or current model doesn't work
    for model in models:
        try:
            # Using the Gemini API, Gemini is asked to generate a synonym for the fourth word in random_vocab, and to generate two wrong synonyms for the word
            response = client.models.generate_content(model = model, contents = f"In English, generate a synonym for the word {random_vocab[3]['vocab_word']}, and generate two wrong options in English for {random_vocab[3]['vocab_word']}",
                # Using json, types.GenerateContentConfig includes the specifications of how to generate and save the response
                config = types.GenerateContentConfig(response_mime_type = "application/json",
                    # response_schema specifies the fields Gemini should return.
                    response_schema = {
                        "type": "OBJECT",
                        # Specifies the values that can be returned
                        "properties": {
                            "synonym": {"type": "STRING"},
                            "wrong_option1": {"type": "STRING"},
                            "wrong_option2": {"type": "STRING"} 
                        },
                        # Specifies the values that need to be returned
                        "required": ["synonym", "wrong_option1", "wrong_option2"]
                    },
                    # These are additional instructions given to Gemini, to ensure the responses are correct
                    system_instruction = "Generate one accurate synonym and two wrong options that are not related to the original word. Use proper spelling and all required accent marks. " \
                                        "Capitalize only the first letter of each word. No markdown formatting. Do not use romanization or Latin characters to represent words or sentences in languages that use non-Latin writing systems.")
            )

            # Parses the json response and returns a dictionary
            response = json.loads(response.text)

            # By using the keys specified with json, each wrong option generated is appended to response_list
            response_list.append(response["synonym"])
            response_list.append(response["wrong_option1"])
            response_list.append(response["wrong_option2"])

            # If there is an error, the function continues to the next model
            return response_list

        # If there is an error, the function continues to the next model
        except:
            continue


# Creates and defines the function question5_gemini()
def question5_gemini(random_vocab):
    '''
    Generates two wrong translations for the fifth vocabulary word in random_vocab.

    Argument:
        random_vocab: A list containing the vocabulary words and their information.
    '''
    
    # Initializes response_list, the variable that the function will return
    response_list = []

    # Saves a list of models that can be used if a model doesn't work because of a server overload or usage limits
    models = ["gemini-3.5-flash-lite", "gemini-2.5-flash-lite", "gemini-2.5-flash", "gemini-2.0-flash", "gemini-3.1-flash-lite", "gemini-3.1-flash-lite-preview"]

    # The for loop goes over each model in models, if the first or current model doesn't work
    for model in models:
        try:
            # Using the Gemini API, Gemini is asked to generate two wrong translations for the fifth word in random_vocab, in the language selected by the user
            response = client.models.generate_content(model = model, contents = f"In English, generate two wrong translations for {random_vocab[4]['translation']}",
                # Using json, types.GenerateContentConfig includes the specifications of how to generate and save the response
                config = types.GenerateContentConfig(response_mime_type = "application/json",
                    # response_schema specifies the fields Gemini should return.
                    response_schema = {
                        "type": "OBJECT",
                        # Specifies the values that can be returned
                        "properties": {
                            "wrong_option1": {"type": "STRING"},
                            "wrong_option2": {"type": "STRING"} 
                        },
                        # Specifies the values that need to be returned
                        "required": ["wrong_option1", "wrong_option2"]
                    },
                    # These are additional instructions given to Gemini, to ensure the responses are correct
                    system_instruction = "Only generate the words asked for. Use proper spelling and all required accent marks. Capitalize only the first letter of each word. Do not return the words in uppercase. " \
                        "No markdown formatting. The translation has to be done to English, so the wrong options have to be in English. Do not use romanization or Latin characters to represent words or sentences in " \
                        "languages that use non-Latin writing systems.")
            )

            # Parses the json response and returns a dictionary
            response = json.loads(response.text)

            # By using the keys specified with json, each wrong option generated is appended to response_list
            response_list.append(response["wrong_option1"])
            response_list.append(response["wrong_option2"])

            # If there is an error, the function continues to the next model
            return response_list

        # If there is an error, the function continues to the next model
        except:
            continue