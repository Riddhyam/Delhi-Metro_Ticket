from metro_graph import build_graph_from_lines, ALL_LINES

graph = build_graph_from_lines(ALL_LINES)
print("kashmere gate" in graph)
print("rajiv chowk" in graph)
print("shaheed sthal (new bus adda)" in graph)
print(graph.get("kashmere gate", []))
