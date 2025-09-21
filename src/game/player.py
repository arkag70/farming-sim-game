class Player:
    def __init__(self, name="Dummy"):
        self.name = name
        self.crops_selected = []
        self.harvested_crops = []
        self.total_rewards = 0

    def select_crop(self, crop):
        self.crops_selected.append(crop)

    def harvest_crop(self, crop):
        if crop in self.crops_selected:
            self.crops_selected.remove(crop)
            self.harvested_crops.append(crop)
            self.total_rewards += crop.market_value()

    def get_summary(self):
        return {
            "name": self.name,
            "crops_selected": [crop.name for crop in self.crops_selected],
            "harvested_crops": [crop.name for crop in self.harvested_crops],
            "total_rewards": self.total_rewards
        }