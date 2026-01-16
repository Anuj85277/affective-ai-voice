from emotion_detector import detect_emotion
from voice_mapper import map_voice_params
from tts_engine import speak

def main():
    text = input("Enter text: ")

    emotion, intensity = detect_emotion(text)
    print(f"Detected Emotion: {emotion} (intensity: {intensity})")

    rate, volume = map_voice_params(emotion, intensity)
    print(f"Voice Params → Rate: {rate}, Volume: {volume}")

    speak(text, rate, volume)

if __name__ == "__main__":
    main()
