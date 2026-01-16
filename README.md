# The Empathy Engine

The Empathy Engine converts text into emotionally expressive speech.

## How it works
1. Detects emotion using VADER sentiment analysis
2. Maps emotion to voice parameters (rate & volume)
3. Generates audio using pyttsx3

## Run
pip install -r requirements.txt  
python main.py
