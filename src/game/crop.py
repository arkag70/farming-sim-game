class Crop:
    def __init__(self, name, sowing_day, harvesting_day):
        self.crop_name = name
        self.sowing_day = sowing_day
        self.blooming_time = None
        self.harvesting_day = harvesting_day
        self.absorption = 0.0

    def calculate_absorption(self, soil_quality, moisture, nutrients):
        # Example calculation for absorption based on inputs
        self.absorption = (soil_quality + moisture + nutrients) / 3
        return self.absorption

    def market_value(self, price_per_unit):
        if self.absorption > 90:
            return price_per_unit * 1.5  # High price
        elif self.absorption > 75:
            return price_per_unit * 1.2  # Moderate price
        elif self.absorption > 50:
            return price_per_unit * 0.8  # Low price
        else:
            return 0  # Scrapped

    def __str__(self):
        return f"Crop(type={self.crop_type}, sowing_day={self.sowing_day}, absorption={self.absorption})"