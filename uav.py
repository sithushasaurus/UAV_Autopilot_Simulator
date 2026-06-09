import math
import time

class UAV:
    def __init__(self):
        self.x = 0.0
        self.y = 0.0
        self.altitude = 80.0
        self.battery = 100.0

        self.x_history = []
        self.y_history = []
        self.altitude_history = []
        self.battery_history = []
        self.time_history = []

        self.time = 0

    def move_towards(self, target_x, target_y):

        # direction vector
        dx = target_x - self.x
        dy = target_y - self.y

        distance = math.sqrt(dx**2 + dy**2)

        # stop updating if close enough
        if distance < 1:
            return

        # normalize direction
        dx /= distance
        dy /= distance

        speed = 1.0

        # update position
        self.x += dx * speed
        self.y += dy * speed

        

        # battery drain
        self.battery -= 0.05

        # log history
        self.x_history.append(self.x)
        self.y_history.append(self.y)
        self.altitude_history.append(self.altitude)
        self.battery_history.append(self.battery)

        self.time += 1
        self.time_history.append(self.time)

        # slow simulation slightly (helps visibility/debugging)
        time.sleep(0.005)

    def status(self):
        print(
            f"Position: ({self.x:.2f}, {self.y:.2f}) | "
            f"Altitude: {self.altitude:.2f} m | "
            f"Battery: {self.battery:.1f}%"
        )