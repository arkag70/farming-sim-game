from collections import deque
import pandas as pd

class DatasetManager:
    def __init__(self, cloud_service):
        self.cloud_service = cloud_service
        self.dataset = pd.DataFrame(columns=["player_id", "variables", "absorption"])
        self.entry_queue = deque(maxlen=10)

    def add_entry(self, player_id, variables, absorption):
        new_entry = {"player_id": player_id, "variables": variables, "absorption": absorption}
        self.entry_queue.append(new_entry)

        if len(self.entry_queue) == 10:
            self.process_entries()

    def process_entries(self):
        sorted_entries = sorted(self.entry_queue, key=lambda x: x["absorption"], reverse=True)
        top_entries = sorted_entries[:5]
        self.dataset = self.dataset.append(top_entries, ignore_index=True)
        self.entry_queue.clear()
        self.cloud_service.update_dataset(self.dataset)

    def get_top_players(self, n=3):
        return self.dataset.nlargest(n, "absorption")

    def save_to_cloud(self):
        self.cloud_service.upload_dataset(self.dataset)