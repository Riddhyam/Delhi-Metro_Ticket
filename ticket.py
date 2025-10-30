from metro_graph import bfs_shortest_path
import csv
from datetime import datetime


PRICE_PER_STATION = 10

def generate_ticket(start, end, graph, stations):
    path = bfs_shortest_path(graph, start.name, end.name)
    if not path:
        print("No path found!")
        return

    stations_crossed = len(path) - 1
    price = stations_crossed * PRICE_PER_STATION
    ticket_id = f"T{start.name[:3].upper()}{end.name[:3].upper()}{datetime.now().strftime('%H%M%S')}"


    line_changes = detect_line_changes(path, stations)

    print("\n----- Metro Ticket -----")
    print(f"Ticket ID: {ticket_id}")
    print(f"From: {start.name} ({start.line_color})")
    print(f"To: {end.name} ({end.line_color})")
    print(f"Stations Crossed: {stations_crossed}")
    print(f"Price: ₹{price}")
    print(f"\nRoute: {' -> '.join(path)}")

    if line_changes:
        print("\nLine Changes:")
        for change in line_changes:
            print(f"🔁 Change from {change['from']} Line to {change['to']} Line at {change['at']}")
    else:
        print("\nNo line changes required!")

    print("------------------------")

    save_ticket(ticket_id, start.name, end.name, price, path, line_changes)


def detect_line_changes(path, stations):
    
    station_map = {s.name: s.line_color for s in stations}
    changes = []

    for i in range(len(path) - 1):
        curr_station = path[i]
        next_station = path[i + 1]
        curr_line = station_map.get(curr_station)
        next_line = station_map.get(next_station)

        if curr_line != next_line:
            changes.append({
                "at": next_station,
                "from": curr_line,
                "to": next_line
            })

    return changes


def save_ticket(ticket_id, start, end, price, path, line_changes):
    with open("tickets.csv", "a", newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([
            ticket_id,
            start,
            end,
            price,
            " -> ".join(path),
            "; ".join([f"{c['from']}→{c['to']} at {c['at']}" for c in line_changes])
        ])
