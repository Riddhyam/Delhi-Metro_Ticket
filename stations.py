import csv

class Station:
    price_per_station = 10

    def __init__(self, station_id, name, line_color):
        self.station_id = station_id
        self.name = name.strip()
        self.line_color = line_color.strip()

def load_stations(file_path):
    stations = []
    with open(file_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            stations.append(Station(row['station_id'], row['station_name'], row['line_color']))
    return stations

def search_stations(query, stations):
    return [s for s in stations if query.lower() in s.name.lower()]
