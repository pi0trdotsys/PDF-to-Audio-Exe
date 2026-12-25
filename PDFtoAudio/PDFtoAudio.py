import argparse
import os
import sys
from PyPDF2 import PdfReader
import pyttsx3

# The texts are shared with the window version and lie one folder higher
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from i18n import LANGUAGES, load_choice, set_language, t

# Polish, English or the language chosen in the window version
set_language(load_choice())
parser = argparse.ArgumentParser()
parser.add_argument("--lang", choices=LANGUAGES, help=t("help_lang"))
language = parser.parse_args().lang
if language:
    set_language(language)

# The studio logo as plain text, because a console cannot show a picture
print("{N.} NullPointer Studio\n")

# Get the PDF file name from the user
file_name = input(t("ask_name")) + ".pdf"

# Path to the current directory
current_directory = os.getcwd()

# Path to the PDF file
pdf_path = os.path.join(current_directory, file_name)

# Check if the file exists
if os.path.exists(pdf_path):
    print(t("found", file=file_name))
    
    # Read text from the PDF file
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()

    if text.strip():
        # Initialize pyttsx3
        engine = pyttsx3.init()

        # The Windows speech engine writes WAV, whatever the file is called
        wav_output = file_name.replace(".pdf", ".wav")
        wav_path = os.path.join(current_directory, wav_output)

        # Set voice and speed settings
        engine.setProperty('rate', 200)  # Set speed (default is 200)

        # Convert text to speech
        engine.save_to_file(text, wav_path)
        engine.runAndWait()
        
        print(t("saved_here", file=wav_output))
    else:
        print(t("no_text"))
else:
    print(t("not_found", file=file_name))
