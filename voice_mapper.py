def map_voice_params(emotion, intensity):
    rate = 150
    volume = 1.0

    if emotion == "happy":
        rate += int(30 * intensity)
        volume = min(1.0, 0.8 + intensity)

    elif emotion == "frustrated":
        rate -= int(30 * abs(intensity))
        volume = max(0.6, 1.0 - abs(intensity))

    return rate, volume
