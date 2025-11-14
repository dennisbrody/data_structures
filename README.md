# Ambulance Dispatch System - D795 Performance Assessment

## Project Overview

Two working prototypes of an automated ambulance dispatch system that selects optimal routes and dispatches ambulances to emergency calls based on priority and travel time.

**Prototype 1:** Dijkstra's Algorithm  
**Prototype 2:** Bellman-Ford Algorithm

---

## Project Structure

```
[StudentID]_D795_PT1/               [StudentID]_D795_PT2/
├── main.py                         ├── main.py
├── dijkstra.py                     ├── bellman_ford.py
├── dispatcher.py                   ├── dispatcher.py
├── data_loader.py                  ├── data_loader.py
├── routing_graph.py                ├── routing_graph.py
├── embedded_counters.py            ├── embedded_counters.py
├── metrics.py                      ├── metrics.py
├── config.py                       ├── config.py
└── [CSV data files]                └── [CSV data files]
```

---

## Installation and Setup

```bash
# Clone repository
git clone https://gitlab.com/wgu-gitlab-environment/student-repos/lbrody2/d795-applied-algorithms-and-reasoning

# Run Prototype 1
cd 012295379_D795_PT1
python main.py

# Run Prototype 2
cd ../012295379_D795_PT2
python main.py
```

---

## How It Works

1. **Load Data:** Reads CSV files into graph structure, ambulance list, and prioritized call queue
2. **Process Calls:** Dispatches highest priority calls first (Priority 1→2→3), FIFO within same priority
3. **Select Ambulance:** Calculates fastest route for each ambulance, selects one with shortest time
4. **Route Calculation:** 
   - PT1: Dijkstra's Algorithm - O((E + V) log V)
   - PT2: Bellman-Ford Algorithm - O(V × E)
5. **Log Dispatch:** Appends record to `/var/log/ambulance_call_log.csv`
6. **Reset:** Returns ambulance to staging location, processes next call

---

## Data Files

### Input Files (CSV)
- **location_network.csv** - Road network: 6 nodes, 42 edges with travel times and traffic delays
- **ambulance.csv** - 3 ambulances with staging locations
- **calls.csv** - 100 emergency calls with locations and types
- **call_priority.csv** - Priority mappings (1=highest, 3=lowest)

### Output File
**ambulance_call_log.csv** - Dispatch records with format:
```
CallID=1,CallType=Stroke,CallLocation=Intersection D,SelectedAmbulance=Ambulance 1,Route=Intersection A->Intersection D,TimeToLocationSeconds=7.12,TravelSeconds=7.12,DelaySeconds=0.0
```

---

## Algorithms

### Dijkstra's Algorithm (PT1)

**How it works:** Uses min-heap priority queue to explore shortest paths from start node. Processes nodes by minimum known distance, relaxing edges until goal reached.

**Time Complexity:** O((E + V) log V) ≈ O(48 log 6)  
**Space Complexity:** O(V)

**Advantages:**
- Fast and efficient for positive weights
- Guaranteed optimal solution
- Industry standard for routing

**Disadvantages:**
- Cannot handle negative weights
- More complex implementation

### Bellman-Ford Algorithm (PT2)

**How it works:** Relaxes all edges V-1 times, updating distances if shorter paths found. Simpler iterative approach.

**Time Complexity:** O(V × E) ≈ O(6 × 84)  
**Space Complexity:** O(V + E)

**Advantages:**
- Simpler conceptual model
- Handles negative weights
- Can detect negative cycles

**Disadvantages:**
- Significantly slower (5-10x)
- Inefficient for sparse graphs
- Not suitable for real-time use

---

