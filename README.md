# README.md
# 🚗 Sensor-to-Vehicle Prompt Optimizer (S2V)

A research-grade pipeline that transforms real-time sensor data (YOLOv8 object detection) into optimized prompts for Large Language Models (LLMs) to assist decision-making in autonomous vehicles.

This project implements a genetic algorithm to optimize prompts based on latency, token cost, and semantic richness, simulating real-world AV communication between sensors and decision modules.

---

## 🧠 Core Components

| Module                  | Description                                                |
|-------------------------|------------------------------------------------------------|
| `yolo_detector.py`      | Detects objects from road images using YOLOv8              |
| `llm_interface.py`      | Sends prompts to LLMs using OpenRouter API                 |
| `fitness_evaluator.py`  | Evaluates prompt responses based on latency, tokens, semantics |
| `prompt_optimizer.py`   | Runs genetic evolution to optimize prompts                 |
| `plot_results.py`       | Visualizes prompt evolution and fitness scores             |
| `optimization_log.csv`  | Logs all generations and scores for analysis               |

---

## 🛠️ How It Works

1. Detect objects (e.g., pedestrians, signs) via YOLOv8
2. Convert detections into natural language prompts
3. Send prompts to an LLM using OpenRouter API
4. Evaluate responses for quality, latency, and length
5. Optimize prompts over generations using a genetic algorithm

---

## 📊 Fitness Evaluation Metrics

- **Latency**: Response time from LLM
- **Token Cost**: Number of tokens in response
- **Semantic Score**: Safety-related keyword presence (e.g., “stop”, “yield”)
- **Overall Fitness**: Weighted score of the above

---

## 📈 Visualization

Run:
```bash
python plot_results.py
