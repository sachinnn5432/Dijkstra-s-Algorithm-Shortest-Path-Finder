import tkinter as tk
from tkinter import messagebox, ttk
import heapq

# -------------------- DIJKSTRA'S ALGORITHM FUNCTION --------------------
def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    previous_nodes = {node: None for node in graph}
    distances[start] = 0
    pq = [(0, start)]

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous_nodes[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))

    return distances, previous_nodes


def get_path(previous_nodes, start, target):
    path = []
    current = target
    # If target was never reached (previous_nodes chain is all None and target != start),
    # this will still return [target]; we'll handle unreachable nodes in display.
    while current is not None:
        path.insert(0, current)
        current = previous_nodes[current]
    return path


# -------------------- FUNCTION TO READ INPUT & SHOW OUTPUT --------------------
def find_shortest_paths():
    try:
        # Read input graph from user
        nodes_raw = entry_nodes.get()
        if not nodes_raw.strip():
            messagebox.showerror("Input Error", "Please enter at least one node.")
            return

        nodes = [n.strip() for n in nodes_raw.split(',') if n.strip()]
        edges_input = text_edges.get("1.0", tk.END).strip().split('\n')
        start_node = entry_start.get().strip()

        if start_node == "":
            messagebox.showerror("Input Error", "Please enter a start node.")
            return

        # Validate start node presence
        if start_node not in nodes:
            messagebox.showerror("Input Error", f"Start node '{start_node}' is not in node list.")
            return

        # Initialize graph
        graph = {node: {} for node in nodes}

        # Parse edges. Accept blank lines.
        for line in edges_input:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            if len(parts) != 3:
                messagebox.showerror("Input Error", "Each edge must be in format: A B 4")
                return
            u, v, w = parts
            u = u.strip()
            v = v.strip()
            # Validate nodes used in edges exist in node list
            if u not in graph or v not in graph:
                messagebox.showerror("Input Error", f"Edge uses unknown node: {u} or {v}")
                return
            try:
                w = float(w)
            except ValueError:
                messagebox.showerror("Input Error", f"Weight must be a number: '{w}'")
                return
            graph[u][v] = w
            graph[v][u] = w  # undirected graph

        # Run Dijkstra’s Algorithm
        distances, previous_nodes = dijkstra(graph, start_node)

        # Display results (with paths). Handle unreachable nodes.
        result_lines = [f"Shortest paths from {start_node}:"]
        for node in nodes:
            dist = distances.get(node, float('inf'))
            if dist == float('inf'):
                result_lines.append(f"{start_node} → {node} = unreachable")
            else:
                path = get_path(previous_nodes, start_node, node)
                # if path does not start with start_node (unreachable), show only node
                if not path or path[0] != start_node:
                    path_str = node
                else:
                    path_str = " → ".join(path)
                # Format distance: if integer-like, show without .0
                if dist.is_integer():
                    dist_display = int(dist)
                else:
                    dist_display = dist
                result_lines.append(f"{start_node} → {node} = {dist_display}   via {path_str}")

        result_text = "\n".join(result_lines)
        label_result.config(text=result_text)

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong: {e}")


# -------------------- GUI DESIGN --------------------
root = tk.Tk()
root.title("Dijkstra’s Shortest Path Finder")
root.geometry("700x600")
root.config(bg="#f5f7fa")

title = tk.Label(root, text="Dijkstra’s Algorithm - Shortest Path Finder",
                 font=("Arial", 18, "bold"), bg="#f5f7fa", fg="#2c3e50")
title.pack(pady=10)

# Nodes input
tk.Label(root, text="Enter nodes (comma separated):", bg="#f5f7fa", font=("Arial", 12)).pack()
entry_nodes = tk.Entry(root, width=50, font=("Arial", 12))
entry_nodes.pack(pady=5)
entry_nodes.insert(0, "A,B,C,D,E")

# Edges input
tk.Label(root, text="Enter edges (Format: Node1 Node2 Weight):", bg="#f5f7fa", font=("Arial", 12)).pack()
text_edges = tk.Text(root, height=8, width=50, font=("Courier", 11))
text_edges.pack(pady=5)
text_edges.insert(tk.END, "A B 4\nA C 2\nB C 1\nB D 5\nC D 8\nC E 10\nD E 2\n")

# Start node input
tk.Label(root, text="Enter start node:", bg="#f5f7fa", font=("Arial", 12)).pack()
entry_start = tk.Entry(root, width=10, font=("Arial", 12))
entry_start.pack(pady=5)
entry_start.insert(0, "A")

# Button
tk.Button(root, text="Find Shortest Paths", font=("Arial", 12, "bold"), bg="#3498db",
          fg="white", command=find_shortest_paths).pack(pady=10)

# Output label
label_result = tk.Label(root, text="", bg="white", fg="black", justify="left",
                        font=("Courier", 11), width=70, height=12, relief="solid", anchor="nw")
label_result.pack(pady=10)

root.mainloop()
