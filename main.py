from sensors.sensor import Sensor
from sensors.sensor_group import SensorGroup
from datetime import datetime

def main():
    sensor1 = Sensor(22.5, "OK", datetime(2025, 12, 2, 20, 22, 30))
    sensor2 = Sensor(24.2, "ERROR", datetime(2025, 11, 30, 15, 21, 25))
    sensor3 = Sensor(21.4, "OFFLINE", datetime(2025, 11, 28, 19, 18, 15))
    sensor4 = Sensor(21.7, "OK")
    sensor5 = Sensor(23.2, "OK")

    sensor_list = SensorGroup()

    sensor_list.add_sensor(sensor1)
    sensor_list.add_sensor(sensor2)
    sensor_list.add_sensor(sensor3)
    sensor_list.add_sensor(sensor4)
    sensor_list.add_sensor(sensor5)

    sensor_list.summary()


if __name__ == "__main__":
    main()