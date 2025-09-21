import pygame
import math
import random
from game.crop import Crop

class Plot:
    def __init__(self):
        self.soil_type = dict()
        self.soil_dict = {
            "Sandy" : 1,
            "Clay" : 2,
            "Loamy": 3,
            "Silty": 4,
            "Peaty": 5,
            "Chalky": 6
        }
        for k,v in self.emulate_soil_type():
            self.soil_type[k] = v
        self.density = self.get_soil_density()
        self.nutrients = self.get_soil_nutrients()
        self.moisture = self.get_soil_moisture()
        self.weather = None # Placeholder for weather conditions
        self.sunlight = None # Placeholder for sunlight exposure
        self.temperature = None # Placeholder for temperature
        self.crop_schedule = list()  # List of (crop_name, (start_day, end_day))
        self.selected = False
        self.highlight_time = None
        self.plot_label = ""
        self.set_plot_label(self.soil_type)

    def emulate_soil_type(self):
        # Constituents: sand, silt, clay, organic matter, calcium carbonate
        components = {
            "sand": random.uniform(0, 100),
            "silt": random.uniform(0, 100),
            "clay": random.uniform(0, 100),
            "organic": random.uniform(0, 20),  # usually smaller %
            "calcium": random.uniform(0, 20)   # for chalky soils
        }

        # Normalize to 100%
        total = sum(components.values())
        for k in components:
            components[k] = round((components[k] / total) * 100, 2)

        # Define "ideal soil profiles" (simplified)
        ideal_profiles = {
            "Sandy": {"sand": 80, "silt": 10, "clay": 10, "organic": 2, "calcium": 2},
            "Clay": {"sand": 20, "silt": 20, "clay": 60, "organic": 5, "calcium": 2},
            "Loamy": {"sand": 40, "silt": 40, "clay": 20, "organic": 5, "calcium": 2},
            "Silty": {"sand": 10, "silt": 75, "clay": 15, "organic": 5, "calcium": 2},
            "Peaty": {"sand": 20, "silt": 20, "clay": 20, "organic": 35, "calcium": 5},
            "Chalky": {"sand": 30, "silt": 30, "clay": 20, "organic": 5, "calcium": 15}
        }

        # Distance function (Euclidean)
        def distance(profile1, profile2):
            return math.sqrt(sum((profile1[k] - profile2[k])**2 for k in profile1))

        # Compute distances to each profile
        distances = {soil: distance(components, ideal) for soil, ideal in ideal_profiles.items()}

        # Scale into confidence: closer = higher score
        max_dist = max(distances.values())
        confidences = {soil: round(1 - (dist / max_dist), 3) for soil, dist in distances.items()}

        # Sort by confidence, pick top 3
        sorted_conf = sorted(confidences.items(), key=lambda x: x[1], reverse=True)[:3]

        # Normalize so the top 3 sum to 1 (or 100%)
        total = sum(conf for _, conf in sorted_conf)
        if total > 0:
            normalized_conf = [(soil, conf / total) for soil, conf in sorted_conf]
        else:
            normalized_conf = [(soil, 0) for soil, _ in sorted_conf]

        return normalized_conf

    def get_plot_details(self):
        return {
            "soil_type": self.soil_type,
            "density": self.density,
            "nutrients": self.nutrients,
            "moisture": self.moisture,
            "weather": self.weather,
            "sunlight": self.sunlight,
            "temperature": self.temperature,
        }
    
    def set_plot_label(self, soil_type):
        # soil_type is a dict, but you want to show the top 3 types with confidence
        # Let's use emulate_soil_type() directly for this label
        top_types = self.emulate_soil_type()  # List of (soil, confidence)
        label_lines = []
        for soil, conf in top_types:
            label_lines.append(f"{soil}: {int(conf * 100)}%")
        self.plot_label = label_lines
    
    def get_plot_label(self):
        return self.plot_label
    
    def get_soil_density(self):
        soil_density_ranges = {
            1: (1.4, 1.7),  # Sandy: loose, but can compact
            2: (1.1, 1.6),  # Clay: lower when moist, higher when compacted
            3: (1.1, 1.4),  # Loamy: ideal structure, moderate density
            4: (1.2, 1.5),  # Silty: fine particles, moderate density
            5: (0.9, 1.2),  # Peaty: high organic matter, very low density
            6: (1.2, 1.6)   # Chalky: variable, often moderate to high density
        }
        #based on soil type & constituents get density 
        density = 0.0
        for k,v in self.soil_type.items():
            density_range = soil_density_ranges.get(self.soil_dict[k], (1.2, 1.6))
            density += random.uniform(density_range[0], density_range[1]) * v
        return density
    
    def get_soil_nutrients(self):
        soil_nutrient_factor_ranges = {
            1: (0.30, 0.50),  # Sandy: low to moderate nutrients
            2: (0.65, 0.80),  # Clay: moderate to high nutrients
            3: (0.85, 0.98),  # Loamy: high to very high nutrients
            4: (0.75, 0.90),  # Silty: good to high nutrients
            5: (0.70, 0.88),  # Peaty: moderate to high nutrients (can vary with acidity)
            6: (0.40, 0.60)   # Chalky: low to moderate nutrients
        }
        nutrients = 0.0
        for k,v in self.soil_type.items():
            nutrient_range = soil_nutrient_factor_ranges.get(self.soil_dict[k], (0.40, 0.60))
            nutrients += random.uniform(nutrient_range[0], nutrient_range[1]) * v
        return nutrients

    def get_soil_moisture(self):
        soil_moisture_ranges = {
            1: (0.10, 0.30),  # Sandy: drains quickly, low moisture
            2: (0.40, 0.70),  # Clay: holds water, high moisture
            3: (0.30, 0.50),  # Loamy: balanced moisture
            4: (0.35, 0.55),  # Silty: holds moisture well
            5: (0.50, 0.80),  # Peaty: very high moisture
            6: (0.15, 0.35)   # Chalky: drains well, low to moderate moisture
        }
        moisture = 0.0
        for k,v in self.soil_type.items():
            moisture_range = soil_moisture_ranges.get(self.soil_dict[k], (0.15, 0.35))
            moisture += random.uniform(*moisture_range) * v
        return moisture
    
    def add_crop_cycle(self, crop_name, start_day, end_day):
        self.crop_schedule.append((crop_name, (start_day, end_day)))

    def remove_crop_cycle(self, crop_name):
        self.crop_schedule = [c for c in self.crop_schedule if c[0] != crop_name]

    def get_active_crop(self, day_of_year):
        for crop, (start, end) in self.crop_schedule:
            if start <= day_of_year <= end:
                return crop
        return None
    
    def log(self, msg):
        print(f"[PLOT]: ", msg)

    def update_conditions(self, moisture=None, nutrients=None, temperature=None):
        if moisture is not None:
            self.moisture = moisture
        if nutrients is not None:
            self.nutrients = nutrients
        if temperature is not None:
            self.temperature = temperature

    def is_suitable_for_crops(self):
        # Placeholder for suitability logic based on conditions
        return self.nutrients > 50 and self.moisture > 30 and self.temperature in range(15, 30)
    
# ...existing code...

class PlotGrid:
    def __init__(self, rows=5, cols=5):
        self.rows = rows
        self.cols = cols
        self.grid = [
            [Plot() for _ in range(cols)]
            for _ in range(rows)
        ]

    def on_click(self, row, col):
        plot = self.grid[row][col]
        plot.selected = not plot.selected
        # You can customize this logic as needed
        plot.log(f"Plot {row}, {col} is selected")
        # Example: Toggle a selected state, update conditions, etc.

    def get_plot(self, row, col):
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        else:
            raise IndexError("Plot position out of range.")

    def get_all_plots(self):
        return [plot for row in self.grid for plot in row]

    def update_plot(self, row, col, **kwargs):
        plot = self.get_plot(row, col)
        plot.update_conditions(**kwargs)

# ...existing code...