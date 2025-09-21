# Farming Simulation Game

## Overview
This project is a 2D farming simulation game where players manage a farm by selecting crops, monitoring environmental conditions, and optimizing their harvests for market sales. Players can sow seeds throughout the year, taking into account various factors such as soil type, weather, and crop absorption rates.

## Features
- **Dynamic Crop Management**: Players can choose from a variety of crops to plant based on seasonal availability and market demand.
- **Environmental Simulation**: The game simulates soil conditions, weather patterns, and other environmental factors that affect crop growth.
- **Market System**: Crop prices fluctuate based on supply and demand, with rewards based on crop quality and absorption rates.
- **Player Progression**: Players can track their performance and compete with others for top rankings.

## Project Structure
```
farming-sim-game
├── src
│   ├── game
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── plot.py
│   │   ├── crop.py
│   │   ├── player.py
│   │   ├── calendar.py
│   │   ├── simulation.py
│   │   ├── market.py
│   │   └── utils.py
│   ├── cloud
│   │   ├── __init__.py
│   │   ├── api.py
│   │   └── dataset.py
│   └── config
│       └── settings.py
├── requirements.txt
└── README.md
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd farming-sim-game
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Gameplay Mechanics
- Players can select sowing dates from a calendar and manage their crops based on the absorption of environmental inputs.
- The absorption rate determines the market price of the harvested crops:
  - Above 90%: High prices
  - Above 75%: Moderate prices
  - Above 50%: Low prices
  - Below 50%: Scrapped

## Contribution
Contributions are welcome! Please fork the repository and submit a pull request with your changes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.