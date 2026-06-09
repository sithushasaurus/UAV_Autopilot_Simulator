class Autopilot:
    def __init__(self, target_altitude):
        self.target_altitude = target_altitude
        self.kp = 0.1  # proportional gain

    def control_altitude(self, drone):

        error = self.target_altitude - drone.altitude

        # proportional control
        drone.altitude += self.kp * error