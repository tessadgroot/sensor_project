from sensors.sensor import Sensor
from sensors.sensor_group import SensorGroup
from datetime import datetime
import logging
import pandas as pd


logging.basicConfig(
filename="Sensor_project.log",
level=logging.DEBUG,
format="%(asctime)s - %(levelname)s - %(lineno)d - %(message)s"
)

def main():    
    sensor1 = Sensor(22.5, "OK", datetime(2025, 12, 2, 20, 22, 30))
    sensor2 = Sensor(24.2, "ERROR", datetime(2025, 11, 30, 15, 21, 25))
    sensor3 = Sensor(21.4, "OFFLINE", datetime(2025, 11, 28, 19, 18, 15))
    sensor4 = Sensor(21.7, "OK")
    sensor5 = Sensor(20.5, "OK")
    sensor6 = Sensor(19.5, "OK")

    sensor_tuples = [
    (22.5, "OK", datetime(2025,12,2, 20,22,31)),
    (19.8, "OK", datetime(2025,11,30,9,12,44)),
    (25.1, "OK", "2025-11-29 17:55:11"),
    (23.2, "ERROR", datetime(2025,12,1,10,10,10)),
    (20.4, "OFFLINE", "2025-12-01 04:10:10"),
    (25.2, "BROKEN", "2025-12-01 11:11:11"),      # fout status → test error
    ("twintig", "OK", "2025-12-01 12:12:12"),     # fout value → test error
    (23.3, "OK", "NotATimeStamp"),                # fout timestamp → error
    (21.5, "OK"),                                 # timestamp default
    (18.7, "OK"),                                 # timestamp default
    ]


    sensor_list = SensorGroup()

    sensor_list.add_sensor(sensor1)
    sensor_list.add_sensor(sensor2)
    sensor_list.add_sensor(sensor3)
    sensor_list.add_sensor(sensor4)
    sensor_list.add_sensor(sensor5)
    sensor_list.add_sensor(sensor6)
    sensor_list.from_list(sensor_tuples)
    sensor_list.summary()


if __name__ == "__main__":
    main()