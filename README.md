
# Social Network Analysis – Proof of Concept (Phase 2)
This repository contains the Phase 2 Proof of Concept (PoC) implementation for a social network analysis system built in Python. The project demonstrates core data structure operations—**insertion, deletion, searching, and traversal**—using a custom graph implementation and includes influence analysis metrics such as **Degree Centrality**, **Approximate Betweenness Centrality**, and **PageRank**.

Visualizations are provided using **NetworkX** and **Matplotlib** to display the network structure and influence metrics.


## Project Purpose
This Phase 2 implementation focuses on turning the Phase 1 design into a functioning prototype that demonstrates:
- Graph data structure behavior  
- Core CRUD operations  
- Graph traversal and metric computation  
- Visual confirmation of algorithm behavior  


## Key Features

### **1. Graph Data Structure**
Implemented using:
- `set()` for storing nodes  
- `dict()` adjacency list for edges  
- Supports directed relationships  

### **2. Core Functionalities**
| Functionality | Method | Description |
|---------------|--------|-------------|
| **Insertion** | `add_node()`, `add_edge()` | Adds new users and relationships |
| **Deletion** | `remove_node()`, `remove_edge()` | Removes nodes and/or edges |
| **Searching** | `neighbors(node)` | Retrieves a user’s connections |
| **Traversal** | BFS + PageRank iteration | Drives metric computation |

### **3. Centrality Metrics**
- Degree Centrality  
- Approximate Betweenness Centrality (BFS-based)  
- PageRank  

### **4. Visualizations**
Three graphs are produced:
- Initial graph  
- Graph after insert/delete  
- PageRank influence visualization  

---

## Project Structure
```
/project-phase2
├── graph.py
├── centrality.py
├── pagerank.py
├── visualize.py
├── main.py
└── README.md
```

## How to Run

### **Install dependencies**
```
pip install networkx matplotlib
```

### **Run the project**
```
python main.py
```

