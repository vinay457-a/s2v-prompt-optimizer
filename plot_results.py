import pandas as pd
import matplotlib.pyplot as plt

# Load CSV log
df = pd.read_csv("optimization_log.csv")

# ========== 1. BEST vs AVERAGE FITNESS ==========
grouped = df.groupby("Generation")["Fitness"]
avg_fitness = grouped.mean()
max_fitness = grouped.max()

plt.figure(figsize=(8, 5))
plt.plot(avg_fitness.index, avg_fitness.values, label="Average Fitness", marker='o')
plt.plot(max_fitness.index, max_fitness.values, label="Best Fitness", marker='s')
plt.title("Best vs Average Fitness per Generation")
plt.xlabel("Generation")
plt.ylabel("Fitness Score")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# ========== 2. LATENCY & TOKENS OVER TIME ==========
plt.figure(figsize=(10, 5))
plt.plot(df["Generation"], df["Latency"], label="Latency", marker='o')
plt.plot(df["Generation"], df["Tokens"], label="Token Count", marker='x')
plt.title("Latency and Token Count Across Generations")
plt.xlabel("Generation")
plt.ylabel("Value")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# ========== 3. TOP 5 PROMPTS BY FITNESS ==========
top5 = df.sort_values(by="Fitness", ascending=False).head(5)

plt.figure(figsize=(10, 5))
plt.barh(top5["Prompt"], top5["Fitness"], color='skyblue')
plt.xlabel("Fitness Score")
plt.title("Top 5 Prompts by Fitness")
plt.gca().invert_yaxis()  # Highest fitness on top
plt.tight_layout()
plt.show()
