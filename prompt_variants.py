# prompt_variants.py
import random

def generate_prompts(object_list):
    # Join all detected objects into one string
    base = ", ".join(object_list)

    # Multiple prompt variants
    prompts = [
        f"There are {base}. What should the vehicle do?",
        f"Detected: {base}. Recommended action?",
        f"Driving scene contains: {base}. Suggest next step.",
        f"Camera sees: {base}. Appropriate driving response?",
        f"{base}. What is the safest move?",
    ]

    # Optional: shuffle prompts to simulate mutation
    random.shuffle(prompts)
    return prompts

if __name__ == "__main__":
    # Simulating detected object input from YOLO
    objects = ['25 cars', '6 persons', '4 motorcycles']

    print("Generated Prompt Variants:")
    for prompt in generate_prompts(objects):
        print("-", prompt)
