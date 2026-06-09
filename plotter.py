import matplotlib.pyplot as plt


def plot_flight_path(drone):

    plt.figure(figsize=(8, 6))
    plt.plot(drone.x_history, drone.y_history, marker='o')
    plt.title("UAV Flight Path")
    plt.xlabel("X Position")
    plt.ylabel("Y Position")
    plt.grid(True)


def plot_altitude(drone):

    plt.figure(figsize=(8, 6))
    plt.plot(drone.time_history, drone.altitude_history)
    plt.title("UAV Altitude vs Time")
    plt.xlabel("Time Step")
    plt.ylabel("Altitude (m)")
    plt.grid(True)


def show_plots():
    plt.show()