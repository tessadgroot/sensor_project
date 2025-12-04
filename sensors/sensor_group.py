from sensors.sensor import Sensor


class SensorGroup:
    def __init__(self):
        self.sensors = []
    
    def add_sensor(self, sensor: Sensor):
        self.sensors.append(sensor)

    def get_valid_sensors(self):
        return [s for s in self.sensors if s.is_valid()]

    def min_value(self):
        valid = self.get_valid_sensors()
        if not valid:
            return None
        return min(s.value for s in valid)


    def max_value(self):
        valid = self.get_valid_sensors()
        if not valid:
            return None
        return max(s.value for s in valid)


    def average_value(self):
        avg_sensor = 0
        valid = self.get_valid_sensors()
        if not valid:
            return None
        return sum(s.value for s in valid) / len(valid)
            
    def summary(self):
        valid = self.get_valid_sensors()
        print("Amount of valid sensors: ", len(valid))
        print("Minimum value: ",self.min_value())
        print("Maximum value: ",self.max_value())
        print(f"Average value: {self.average_value():.1f}")


