from stations import load_stations, search_stations
from metro_graph import build_graph_from_lines, load_lines_from_csv  # changed here
from ticket import generate_ticket

def select_station(stations, prompt):
    while True:
        query = input(f"{prompt} (type part of the name): ")
        matches = search_stations(query, stations)
        if not matches:
            print("No station found. Try again.")
            continue

        print("\nMatching stations:")
        for idx, s in enumerate(matches, 1):
            print(f"{idx}. {s.name} ({s.line_color})")

        try:
            choice = int(input("Select the number of your station: "))
            if 1 <= choice <= len(matches):
                return matches[choice - 1]
            else:
                print("Invalid number. Try again.")
        except ValueError:
            print("Please enter a number.")

def main():
    file_path = "stations.csv"

    stations = load_stations(file_path)
    all_lines = load_lines_from_csv(file_path)   
    graph = build_graph_from_lines(all_lines)    

    start_station = select_station(stations, "Enter your start station")
    end_station = select_station(stations, "Enter your destination station")

    generate_ticket(start_station, end_station, graph, stations)

if __name__ == "__main__":
    main()
