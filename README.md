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

