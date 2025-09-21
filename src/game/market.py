class Market:
    def __init__(self):
        self.prices = {}
        self.demand = {}
        self.supply = {}

    def set_price(self, crop_type, price):
        self.prices[crop_type] = price

    def get_price(self, crop_type):
        return self.prices.get(crop_type, 0)

    def update_demand(self, crop_type, demand_value):
        self.demand[crop_type] = demand_value

    def get_demand(self, crop_type):
        return self.demand.get(crop_type, 0)

    def update_supply(self, crop_type, supply_value):
        self.supply[crop_type] = supply_value

    def get_supply(self, crop_type):
        return self.supply.get(crop_type, 0)

    def calculate_reward(self, crop_type, absorption):
        price = self.get_price(crop_type)
        if absorption > 90:
            return price * 1.5  # High quality
        elif absorption > 75:
            return price * 1.2  # Moderate quality
        elif absorption > 50:
            return price * 0.8  # Low quality
        else:
            return 0  # Scrapped

    def adjust_market(self):
        # Logic to adjust market prices based on demand and supply
        for crop_type in self.prices:
            if self.get_demand(crop_type) > self.get_supply(crop_type):
                self.set_price(crop_type, self.get_price(crop_type) * 1.1)  # Increase price
            elif self.get_demand(crop_type) < self.get_supply(crop_type):
                self.set_price(crop_type, self.get_price(crop_type) * 0.9)  # Decrease price