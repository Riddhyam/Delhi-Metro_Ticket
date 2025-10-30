import csv
from collections import deque

def load_lines_from_csv(file_path):
    all_lines = {}
    with open(file_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            color = row['line_color'].strip().capitalize()
            station = row['station_name'].strip()
            all_lines.setdefault(color, []).append(station)
    return all_lines

INTERCHANGES = {
    "Kashmere Gate": ["Red", "Yellow", "Violet"],
    "Rajiv Chowk": ["Blue", "Yellow"],
    "Central Secretariat": ["Yellow", "Violet"],
    "Mandi House": ["Blue", "Violet"],
    "Inderlok": ["Red", "Green"],
    "Kirti Nagar": ["Blue", "Green"],
    "INA": ["Yellow", "Pink"],
    "Lajpat Nagar": ["Violet", "Pink"],
    "Welcome": ["Red", "Pink"],
    "Azadpur": ["Yellow", "Pink"],
    "Janakpuri West": ["Blue", "Magenta"],
    "Hauz Khas": ["Yellow", "Magenta"],
    "Botanical Garden": ["Blue", "Magenta"],
    "Anand Vihar ISBT": ["Blue", "Pink"],
}

def build_graph_from_lines(all_lines):
    graph = {}


    for line_stations in all_lines.values():
        for i in range(len(line_stations) - 1):
            a, b = line_stations[i], line_stations[i + 1]
            graph.setdefault(a, set()).add(b)
            graph.setdefault(b, set()).add(a)

    for interchange, lines in INTERCHANGES.items():
        same_stations = [
            s for line in lines for s in all_lines.get(line, [])
            if interchange.lower() in s.lower()
        ]
        for s1 in same_stations:
            for s2 in same_stations:
                if s1 != s2:
                    graph.setdefault(s1, set()).add(s2)
                    graph.setdefault(s2, set()).add(s1)
    return graph


def bfs_shortest_path(graph, start, goal):
    if start not in graph or goal not in graph:
        return None

    visited = set()
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            for neighbor in graph[node]:
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
    return None

