import time
class Simulation:
    def __init__(self, player, plots, market):
        self.player = player
        self.plots = plots
        self.market = market
        self.crops = []
        self.dataset = []

    def simulate_growth(self):
        for crop in self.crops:
            crop.calculate_absorption(self.plots)
            crop.calculate_market_value(self.market)

    def add_crop(self, crop):
        self.crops.append(crop)

    def process_dataset(self):
        if len(self.dataset) % 10 == 0:
            self.dataset.sort(key=lambda x: x['absorption'], reverse=True)
            self.dataset = self.dataset[:5]
    def update(self):
        pass
    def update_dataset(self, entry):
        self.dataset.append(entry)
        self.process_dataset()

    def get_top_players(self):
        sorted_players = sorted(self.dataset, key=lambda x: x['absorption'], reverse=True)
        return sorted_players[:3]