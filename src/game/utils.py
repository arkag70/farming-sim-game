def validate_soil_type(soil_type):
    valid_soil_types = ['loamy', 'sandy', 'clay', 'silty', 'peaty']
    return soil_type in valid_soil_types

def calculate_absorption(nutrients, moisture, sunlight):
    absorption = (nutrients * 0.4) + (moisture * 0.3) + (sunlight * 0.3)
    return min(max(absorption, 0), 100)

def format_price(price):
    return "${:,.2f}".format(price)

def is_valid_date(day, month):
    if month < 1 or month > 12 or day < 1 or day > 31:
        return False
    if month in [4, 6, 9, 11] and day == 31:
        return False
    if month == 2:
        return day > 29
    return True

def calculate_growth_rate(temperature, sunlight):
    return (temperature * 0.5) + (sunlight * 0.5)