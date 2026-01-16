# 🤖 Empathy Engine — Emotion-Aware AI Voice

The **Empathy Engine** is an AI-powered text-to-speech system that analyzes the *emotion in text* and produces *emotionally expressive speech*. It goes beyond standard TTS by modulating voice parameters like speaking rate and volume to reflect sentiment — making the voice feel more human and empathetic.

This repository includes the complete Python implementation.

---

## 🚀 Features

✔ Detects the sentiment of any input text  
✔ Classifies text as **happy**, **frustrated**, or **neutral**  
✔ Maps emotional intensity to speech rate and volume  
✔ Generates spoken audio using TTS (pyttsx3)  
✔ Saves output as `.wav` audio file  
✔ Works fully offline (no cloud required)

---

## 🧠 How It Works

1. **Text Input** — User enters text.
2. **Emotion Detection** — Uses VADER to analyze sentiment.
3. **Voice Mapping** — Converts emotion into TTS parameters.
4. **Speech Synthesis** — Plays and saves audio using pyttsx3.

This allows the voice to sound calm, energetic, or neutral depending on the sentiment.

---

## 📦 Project Structure

affective-ai-voice/
├── emotion_detector.py # Sentiment classifier
├── voice_mapper.py # Emotion to speech logic
├── tts_engine.py # TTS engine using pyttsx3
├── main.py # Main program
├── test_voice.py # Voice test script
├── output.wav # Sample output audio
├── requirements.txt # Python dependencies
└── README.md # Project documentation


---

## 🛠️ Setup & Installation

### 1️⃣ Clone the Repo
```bash
git clone https://github.com/Anuj85277/affective-ai-voice.git
cd affective-ai-voice

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Run the Project
python main.py


You will be prompted to enter text. After entering it, the program will speak the text and save an audio file.

🧪 Sample Inputs & Expected Behavior
Input Text	Emotion	Voice Style
“This is amazing news!”	Happy	Fast & energetic
“Please fix this issue soon.”	Neutral	Calm professional
“I’m very disappointed with this!”	Frustrated	Slow & calm
🧠 Technical Details

Sentiment Analysis: VADER (Valence Aware Dictionary)

TTS Engine: pyttsx3 using Windows SAPI5 voice

Emotion Mapping: Adjusts rate (speed) and volume proportionally