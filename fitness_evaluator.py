import time
from llm_interface import send_prompt

# Basic scoring based on presence of AV-relevant keywords
def semantic_score(response):
    keywords = ["stop", "pedestrian", "slow down", "yield", "cross", "wait"]
    score = sum(1 for word in keywords if word in response.lower())
    return score / len(keywords)  # Normalize to 0–1

# Token estimation: fallback to word count
def count_tokens(prompt):
    return len(prompt.split())  # rough but safe

# Main evaluator
def evaluate_prompt(prompt):
    start_time = time.time()
    response = send_prompt(prompt)
    latency = time.time() - start_time

    tokens = count_tokens(prompt)
    semantics = semantic_score(response)

    # Fitness = balance of speed, quality, and prompt efficiency
    fitness = (0.4 * (1 / (1 + latency))) + (0.4 * semantics) + (0.2 * (1 / tokens))

    return {
        "prompt": prompt,
        "response": response,
        "latency": round(latency, 3),
        "tokens": tokens,
        "semantic_score": round(semantics, 2),
        "fitness": round(fitness, 4)
    }

if __name__ == "__main__":
    test_prompt = "There are 2 pedestrians and a stop sign. What should the vehicle do?"
    result = evaluate_prompt(test_prompt)
    print(result)
