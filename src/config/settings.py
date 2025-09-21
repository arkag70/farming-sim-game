# Configuration settings for the farming simulation game
SCREEN_WIDTH = 700
SCREEN_HEIGHT = 700
FPS=25
# Crop price thresholds
CROP_PRICE_THRESHOLDS = {
    'high': 90,
    'moderate': 75,
    'low': 50,
    'scrap': 0
}

# Market price multipliers based on absorption
MARKET_PRICE_MULTIPLIERS = {
    'high': 1.5,
    'moderate': 1.2,
    'low': 0.8,
    'scrap': 0
}

# Cloud service configuration
CLOUD_SERVICE_CONFIG = {
    'api_url': 'https://your-cloud-service.com/api',
    'api_key': 'your_api_key_here'
}

# Simulation settings
SIMULATION_SETTINGS = {
    'initial_population': 10,
    'generations': 100,
    'selection_size': 10,
    'elimination_size': 5
}

# Game settings
GAME_SETTINGS = {
    'start_date': '2023-01-01',
    'end_date': '2023-12-31',
    'time_step': 'daily'
}

CROPS = [
    # Sandy Soil
    {"name": "Carrots", "growing_period": 70, "soil_types": ["Sandy", "Peaty"]},
    {"name": "Potatoes", "growing_period": 90, "soil_types": ["Sandy", "Peaty"]},
    {"name": "Peanuts", "growing_period": 120, "soil_types": ["Sandy"]},
    {"name": "Watermelon", "growing_period": 80, "soil_types": ["Sandy"]},
    {"name": "Lettuce", "growing_period": 45, "soil_types": ["Sandy", "Silty"]},
    {"name": "Strawberry", "growing_period": 100, "soil_types": ["Sandy"]},

    # Clay Soil
    {"name": "Rice", "growing_period": 120, "soil_types": ["Clay"]},
    {"name": "Broccoli", "growing_period": 65, "soil_types": ["Clay"]},
    {"name": "Cabbage", "growing_period": 90, "soil_types": ["Clay", "Chalky"]},
    {"name": "Cauliflower", "growing_period": 85, "soil_types": ["Clay"]},
    {"name": "Kale", "growing_period": 60, "soil_types": ["Clay"]},
    {"name": "Soybeans", "growing_period": 100, "soil_types": ["Clay"]},

    # Loamy Soil
    {"name": "Wheat", "growing_period": 120, "soil_types": ["Loamy"]},
    {"name": "Sugarcane", "growing_period": 365, "soil_types": ["Loamy"]},
    {"name": "Cotton", "growing_period": 160, "soil_types": ["Loamy"]},
    {"name": "Tomato", "growing_period": 60, "soil_types": ["Loamy"]},
    {"name": "Onion", "growing_period": 110, "soil_types": ["Loamy", "Peaty"]},
    {"name": "Vegetables & Pulses", "growing_period": 80, "soil_types": ["Loamy"]},

    # Silty Soil
    {"name": "Maize (corn)", "growing_period": 100, "soil_types": ["Silty"]},
    {"name": "Sugar beet", "growing_period": 90, "soil_types": ["Silty"]},
    {"name": "Cucumber", "growing_period": 55, "soil_types": ["Silty"]},
    {"name": "Spinach", "growing_period": 45, "soil_types": ["Silty", "Chalky"]},
    {"name": "Lettuce", "growing_period": 45, "soil_types": ["Silty", "Sandy"]},
    {"name": "Grasses", "growing_period": 60, "soil_types": ["Silty"]},

    # Peaty Soil
    {"name": "Cranberries", "growing_period": 90, "soil_types": ["Peaty"]},
    {"name": "Blueberries", "growing_period": 150, "soil_types": ["Peaty"]},
    {"name": "Carrots", "growing_period": 70, "soil_types": ["Peaty", "Sandy"]},
    {"name": "Celery", "growing_period": 130, "soil_types": ["Peaty"]},
    {"name": "Onions", "growing_period": 110, "soil_types": ["Peaty", "Loamy"]},
    {"name": "Potatoes", "growing_period": 90, "soil_types": ["Peaty", "Sandy"]},

    # Chalky Soil
    {"name": "Barley", "growing_period": 90, "soil_types": ["Chalky"]},
    {"name": "Spinach", "growing_period": 45, "soil_types": ["Chalky", "Silty"]},
    {"name": "Beets", "growing_period": 60, "soil_types": ["Chalky"]},
    {"name": "Cabbage", "growing_period": 90, "soil_types": ["Chalky", "Clay"]},
    {"name": "Asparagus", "growing_period": 120, "soil_types": ["Chalky"]},
    {"name": "Lavender", "growing_period": 90, "soil_types": ["Chalky"]},
]