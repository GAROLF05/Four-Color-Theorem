# Four-Color Theorem Map Coloring Project

This project is a Python implementation of a greedy algorithm to color the vertices of a graph, inspired by the Four-Color Theorem. The program reads a graph from a file, assigns colors to each vertex such that no two adjacent vertices share the same color, and visualizes the result.

## Features

- **Graph Representation**: Implements a custom `graph` class to store vertices, edges, adjacency lists, and color assignments.
- **File Input**: Reads the number of vertices and edges from a user-specified file.
- **Greedy Coloring Algorithm**: Colors each vertex using at most four colors (red, green, blue, yellow), ensuring adjacent vertices have different colors.
- **Color Histogram**: Tracks the usage of each color to minimize the introduction of new colors.
- **Visualization**: Uses `matplotlib` and `networkx` to display the colored graph.

## How It Works

1. **Graph Construction**
   - The user provides a file containing the number of vertices and the list of edges.
   - The program builds the graph using adjacency lists.

2. **Greedy Coloring**
   - The first vertex is colored red.
   - For each subsequent vertex, the algorithm:
     - Checks the colors of adjacent vertices.
     - Removes those colors from the list of available colors.
     - Chooses the least-used available color (to avoid introducing a new color if possible).
     - Assigns that color to the vertex.
   - This process is a practical demonstration of the Four-Color Theorem, which states that any planar map can be colored with at most four colors so that no two adjacent regions share a color.

3. **Visualization**
   - The final colored graph is displayed using `networkx` and `matplotlib`, with each node colored according to its assigned color.

## Usage

1. **Prepare a Graph File**
   - The file should start with the number of vertices, followed by lines listing each edge as two integers (vertex indices).

2. **Run the Program**
   ```powershell
   python main.py
   ```
   - Enter the file name when prompted.

3. **View the Output**
   - The program prints the adjacency list and color assignments.
   - A visual representation of the colored graph is shown.

## Educational Notes

- This project demonstrates the application of graph theory and the Four-Color Theorem in a computational setting.
- The greedy algorithm used here is not guaranteed to always use the minimum number of colors for every graph, but it will not exceed four for planar graphs.
- The code is well-commented to help users understand each step of the process.

## Requirements

- Python 3.x
- `matplotlib` and `networkx` libraries (for visualization)

## Authors

Clara Goussanou  
Nameer Hanif  
Lauren Zhou  

Instructor: Mariah Hamel

---

Feel free to use, modify, and learn from this project to explore graph coloring and the Four-Color Theorem!
