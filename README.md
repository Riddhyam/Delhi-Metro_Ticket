# 🏙️ Delhi Metro Ticket System

A Python-based project that simulates the **Delhi Metro ticketing system**, allowing users to:
- Search metro stations across all lines 🚇  
- Find the **shortest route** between any two stations 🗺️  
- Automatically detect and display **line interchanges** 🔁  
- Generate a detailed **ticket with fare calculation** 💳  
- Save tickets in a CSV file for record-keeping 📂  

---

## 🧠 How It Works

- Data is stored in `stations.csv`, containing all metro lines and stations.  
- `metro_graph.py` builds a graph structure connecting all stations.  
- `bfs_shortest_path()` finds the shortest route between two stations.  
- `ticket.py` generates and saves ticket details.  
- `main.py` is the entry point for user interaction.

---

## ⚙️ Run the Project

```bash
python main.py
