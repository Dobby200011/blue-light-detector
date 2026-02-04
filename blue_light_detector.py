import random
import time

# Simulated blue light intensity levels (in arbitrary units)
THRESHOLD = 70

print("Blue Light Detector Started...\n")

while True:
    blue_light_intensity = random.randint(0, 100)

    print(f"Blue Light Intensity: {blue_light_intensity}")

    if blue_light_intensity > THRESHOLD:
        print("⚠️ WARNING: High blue light detected!")
    else:
        print("Blue light level is safe.")

    print("-" * 30)
    time.sleep(2)
