# 🌸 Flowers Evolution Genetic Algorithm

An interactive Python project that uses a **genetic algorithm** to evolve flower designs based on user interaction.

The application displays a population of eight flowers. The time users spend hovering over each flower determines its fitness and influences which designs are selected for the next generation.

## How It Works

Each flower is represented by an eight-gene chromosome defining:

- Center size and RGB color.
- Petal RGB color.
- Number of petals.

The genetic algorithm applies three operations:

1. **Selection:** Selects the four flowers with the highest accumulated hover time.
2. **Crossover:** Exchanges genes between randomly selected flower pairs.
3. **Mutation:** Randomly modifies genes with a 5% mutation probability.

The process repeats to generate new flower populations.

## Technologies

- Python
- Tkinter
- Genetic Algorithms
- Object-Oriented Programming

## Getting Started

**Requirements:** Python 3.10 or later with Tkinter support.

Clone the repository:

```bash
git clone https://github.com/farahdawod/Flowers-Evolution-Genetic-Algorithm.git
cd Flowers-Evolution-Genetic-Algorithm
```

Run the application:

```bash
python main.py
```

## Project Structure

| File | Description |
|---|---|
| `flower.py` | Flower representation and chromosome |
| `generation.py` | Selection, crossover, and mutation |
| `main.py` | Population initialization and application entry point |
| `ui.py` | Tkinter interface and visualization |

**Project goal:** Explore evolutionary algorithms through an interactive, human-guided fitness function.
