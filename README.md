# CitySim-v2: An Agent-Based Model of Emergent Segregation

This is a "Pi-shaped" project demonstrating **Agent-Based Modeling (ABM)**. It rebuilds the classic Schelling Segregation Model to show how complex, system-wide behavior can **emerge** from simple, local agent rules.

**Skills:** Agent-Based Modeling (Python, Mesa), Complex Systems, Simulation

## The "Pi-Shaped" Payoff

This project is a study in "bottom-up" simulation. Unlike a "top-down" model (like `CafeSim-ISI`), we don't model the whole system. We model the individual agents and let the system's behavior emerge from their interactions.

### The Model
* A 20x20 grid with two agent types ("Red" and "Blue").
* **The Rule:** Agents are "tolerant," needing only 3 of their 8 neighbors to be the same color to be "happy."
* **The Action:** If an agent is "unhappy" (< 3 similar neighbors), it moves to a random empty cell.

### The Emergent Result
The simulation proves a counter-intuitive, "emergent" truth:
1.  **Start:** The grid begins randomly mixed ("salt-and-pepper").
2.  **Convergence:** The system quickly converges to a stable state (in ~690 steps) where 100% of agents are "happy."
3.  **Emergence:** This "happy" stable state is **not** an integrated city. It is a highly **segregated** city, with distinct "Red" and "Blue" neighborhoods.

This demonstrates that system-wide segregation can emerge *without* any individual agent being intolerant or racist.

## How to Run (Mesa 2.x)

This project uses the stable **Mesa 2.x** library.
1.  Create a virtual environment.
2.  Install dependencies: `pip install -r requirements.txt`
3.  Run the server: `python3 run.py`
4.  The server will launch at `http://127.0.0.1:8521`.