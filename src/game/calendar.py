class Calendar:
    def __init__(self):
        self.days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        self.current_month = 0
        self.current_day = 1

    def advance_day(self):
        if self.current_day < self.days_in_month[self.current_month]:
            self.current_day += 1
        else:
            self.current_day = 1
            if self.current_month < 11:
                self.current_month += 1
            else:
                self.current_month = 0  # Reset to January

    def get_current_date(self):
        return (self.current_month + 1, self.current_day)

    def is_sowing_season(self, crop):
        # Placeholder for actual logic to determine if it's the right season for the crop
        return True

    def reset_calendar(self):
        self.current_month = 0
        self.current_day = 1