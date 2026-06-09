import math

from plotter import plot_flight_path, plot_altitude, show_plots
from autopilot import Autopilot
from uav import UAV
from mission import Mission


def distance(x1, y1, x2, y2):
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)


drone = UAV()
mission = Mission()
autopilot = Autopilot(100)

for waypoint in mission.waypoints:

    target_x, target_y = waypoint

    print(f"\nFlying to waypoint {waypoint}")

    while distance(drone.x, drone.y, target_x, target_y) > 1:

        drone.move_towards(target_x, target_y)
        autopilot.control_altitude(drone)
        drone.status()

print("\nMission Complete!")

plot_flight_path(drone)
plot_altitude(drone)
show_plots()