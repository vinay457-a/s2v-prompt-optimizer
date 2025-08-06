import random
import csv
import os
from fitness_evaluator import evaluate_prompt

# Base prompt structure
BASE_PROMPT = "There are {n_ped} pedestrians and a {object}. What should the vehicle do?"

# Create a random prompt
def generate_random_prompt():
    pedestrians = random.choice([1, 2, 3])
    obj = random.choice(["stop sign", "traffic light", "zebra crossing", "school zone"])
    return BASE_PROMPT.format(n_ped=pedestrians, object=obj)

# Mutation
def mutate(prompt):
    return generate_random_prompt()

# Crossover
def crossover(p1, p2):
    part1 = p1.split("and")[0]
    part2 = p2.split("and")[-1]
    return part1 + "and" + part2

# Initialize CSV logging
CSV_FILE = "optimization_log.csv"
def init_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["Generation", "Prompt", "Response", "Latency", "Tokens", "Semantic Score", "Fitness"])

def log_to_csv(gen, result):
    with open(CSV_FILE, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([
            gen,
            result["prompt"],
            result["response"],
            result["latency"],
            result["tokens"],
            result["semantic_score"],
            result["fitness"]
        ])

# Genetic optimization
def optimize_prompts(generations=3, population_size=5):
    init_csv()
    population = [generate_random_prompt() for _ in range(population_size)]

    for gen in range(generations):
        print(f"\n📘 Generation {gen+1}")
        evaluated = []
        for prompt in population:
            result = evaluate_prompt(prompt)
            log_to_csv(gen + 1, result)
            evaluated.append(result)

        evaluated.sort(key=lambda x: x['fitness'], reverse=True)

        print("🥇 Best Prompt:", evaluated[0]['prompt'])
        print("💬 Response:", evaluated[0]['response'])
        print("📊 Fitness Score:", evaluated[0]['fitness'])

        top_prompts = [e['prompt'] for e in evaluated[:2]]
        new_population = top_prompts.copy()

        while len(new_population) < population_size:
            if random.random() < 0.5:
                new_population.append(mutate(random.choice(top_prompts)))
            else:
                new_population.append(crossover(*random.sample(top_prompts, 2)))

        population = new_population

if __name__ == "__main__":
    optimize_prompts(generations=3, population_size=5)
