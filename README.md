# Neuroevolution Predator-Prey Ecosystem

A Python-based simulation where agents evolve neural network "brains" using genetic algorithms (neuroevolution) to learn survival behaviors.

## 🎯 Project Overview

This is a university major project demonstrating Object-Oriented Programming principles with:

- **14 classes** across 3 modules (Biology, Engine, Utilities)
- **PyTorch** neural networks as agent "brains"
- **Genetic algorithms** for evolution (no backpropagation)
- **Gradio** interactive web interface
- **Matplotlib** real-time visualizations

## 🧬 How It Works

1. **Agents:** Predators (red) hunt Prey (green), who seek Food (blue)
2. **Brains:** Each agent has a PyTorch neural network that decides movement
3. **Evolution:** Agents with higher fitness pass their neural network weights to the next generation with mutations
4. **Learning:** Over generations, predators learn to chase and prey learn to flee

## 🚀 Quick Start

### Installation

```bash
pip install torch gradio matplotlib numpy
```

### Run the Simulation

```bash
python main.py
```

Access the web UI at: `http://127.0.0.1:7860`

## 📁 Project Structure

```
OOPS_Project/
├── biology/                 # Agent and entity classes
│   ├── entity.py           # Abstract base class
│   ├── brain.py            # PyTorch neural network
│   ├── predator.py         # Predator agent
│   ├── prey.py             # Prey agent
│   └── food.py             # Food resource
├── engine/                  # Simulation logic
│   ├── world.py            # Grid and collision detection
│   ├── sensor_system.py    # Agent perception
│   ├── fitness_calculator.py  # Distance-based fitness
│   ├── genetic_algorithm.py   # Neuroevolution
│   └── simulation_engine.py   # Main orchestrator
├── utilities/               # Visualization and UI
│   ├── visualizer.py       # Matplotlib renderer
│   ├── data_persistence.py # File-based storage
│   ├── config_manager.py   # Parameter management
│   └── gradio_ui.py        # Gradio interface
├── main.py                  # Entry point
└── README.md
```

## ⚙️ Key Optimizations

This simulation uses aggressive optimizations for **early interactions**:

- **Small dense grid (25×25):** Agents meet frequently
- **Wide vision range (7 cells):** Agents can sense across ~28% of the grid
- **Distance-based fitness:** Rewards getting closer to goals, not just achieving them
- **Clustered spawning:** Agents start in the center 50% of the grid
- **Short generations (75 steps):** Faster iteration

2. **Average Energy vs. Generation:** Monitor energy levels
3. **Average Health vs. Generation:** Track survival metrics

### Parameters (Tunable via Sliders)

- Grid size (15-50)
- Vision range (3-10 cells)
- Initial populations
- Mutation rate (0.01-0.5)

## 📊 Fitness Functions

### Predators

- **Primary:** 100 points per kill
- **Proximity:** Bonus for being close to prey (10 - distance)
- **Survival:** Small bonus for staying alive

### Prey

- **Primary:** 50 points per food eaten
- **Food approach:** Bonus for moving toward food
- **Predator avoidance:** Reward for staying far from danger
- **Survival:** Small bonus for staying alive

## 💾 Data Persistence

The system auto-saves every 10 generations:

- **Statistics:** `saved_data/simulation_stats.json`
- **Best brains:** `saved_data/best_predator_genN.pth`, `saved_data/best_prey_genN.pth`

## 🧪 Expected Results

| Generation | Expected Behavior                           |
| ---------- | ------------------------------------------- |
| 3-5        | Predators start moving toward prey clusters |
| 10-15      | First successful catches                    |
| 30-50      | Prey show fleeing behavior                  |
| 100+       | Complex strategies emerge                   |

## 🛠️ Technical Details

### Neural Network Architecture

- **Input:** 8 features (nearest entity distances and directions)
- **Hidden:** 16 neurons with Tanh activation
- **Output:** 4 actions (UP, DOWN, LEFT, RIGHT)
- **Initialization:** Xavier with gain=0.5 (reduces random thrashing)

### Genetic Algorithm

- **Selection:** Top 30% by fitness
- **Crossover:** Average parent weights
- **Mutation:** Gaussian noise (σ=0.2, decreases over time)
- **Elitism:** Keep top 10% unchanged

## 📝 Requirements

- Python 3.8+
- PyTorch
- Gradio
- Matplotlib
- NumPy

## 🎓 Academic Context

This project demonstrates:

- **OOP Design:** 14 classes with clear separation of concerns
- **Design Patterns:** Strategy (Brain), Observer (Statistics), Factory (Agent creation)
- **Inheritance:** Entity base class with Predator/Prey subclasses
- **Encapsulation:** Private methods, clear interfaces
- **Modularity:** 3 independent modules (Biology, Engine, Utilities)

## 📄 License

Educational project for university coursework.

## 🤝 Contributing

This is a university project, but suggestions are welcome!

---

**Enjoy watching evolution unfold! 🧬🎮**
