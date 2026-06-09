# UAV Autopilot Simulator

## Overview

This project is a Python-based UAV (Unmanned Aerial Vehicle) simulation developed to demonstrate autonomous waypoint navigation and altitude control.

The simulator models a UAV flying a predefined mission while maintaining a commanded altitude through a feedback control system.

This project was developed as a learning exercise in:
- Autonomous systems
- UAV mission planning
- Feedback control
- Aerospace software development
- Python programming

---

## Features

- Autonomous waypoint navigation
- Mission execution using predefined waypoints
- Altitude control system
- Flight path visualisation
- Altitude response visualisation
- Modular software architecture

---

## Project Structure

```text
UAV_Autopilot_Simulator
│
├── autopilot.py
├── mission.py
├── plotter.py
├── uav.py
├── main.py
└── images/
```

---

## Simulation Results

### UAV Flight Path (Original)

![UAV Flight Path Original](images/UAV%20flight%20path%20(original).png)

### UAV Altitude vs Time (Original)

![UAV Altitude Original](images/UAV%20altitude%20vs%20time%20(original).png)

### UAV Flight Path (Updated)

![UAV Flight Path Updated](images/UAV%20flight%20path%20(updated).png)

### UAV Altitude vs Time (Updated)

![UAV Altitude Updated](images/UAV%20altitude%20vs%20time%20(updated).png)

---

## How To Run

Run:

```bash
python main.py
```

The simulator will execute the mission and display the generated plots.

---

## Future Improvements

Potential future developments include:

- Wind disturbance modelling
- PID control implementation
- 3D flight dynamics
- Sensor simulation
- Obstacle avoidance
- GPS waypoint navigation

---

## Author

Sithusha Fernando