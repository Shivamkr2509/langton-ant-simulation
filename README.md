# Langton's Ant Simulation with Pheromones

A Python simulation of Langton's Ant algorithm featuring two ants that interact using pheromones. This project demonstrates emergent behavior through simple rules and probabilistic decision-making.

## Features

- Two ants (red and blue) following Langton's Ant rules
- Pheromone system for ant communication and path influence
- Probabilistic movement based on pheromone strength
- Real-time visualization using Pygame
- Grid-based toroidal world (ants wrap around edges)

## Requirements

- Python 3.6+
- Pygame

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/langtons-ant-simulation.git
   cd langtons-ant-simulation
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the simulation:
```bash
python antsimulation.py
```

The simulation will open a window showing the ants moving on a grid. Close the window to exit.

## How It Works

Each ant follows these rules:
1. On a white cell, turn 90° right; flip to black
2. On a black cell, turn 90° left; flip to white
3. Move forward one cell

Additionally, ants leave pheromones that influence their movement:
- Ants are more likely to follow their own pheromone trails
- They avoid pheromones from the other ant
- Pheromones decay over time

## Configuration

You can modify the following constants in `antsimulation.py`:
- `gridNumber`: Size of the grid (40x40 by default)
- `cellSize`: Size of each cell in pixels (15 by default)
- `fps`: Simulation speed (10 FPS by default)
- `pheromoneDecayTime`: How long pheromones last (5 steps by default)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.