from sensors.sensor import Sensor
import logging
import pandas as pd
from datetime import datetime

logger = logging.getLogger(__name__)


class SensorGroup:

    # Create an empty list for the sensors.
    def __init__(self):
        self.sensors = []
    
    # When a list of tuples is entered this should be called to add to sensors list.
    def from_list(self,list_of_tuples: list):
        for item in range(len(list_of_tuples)):
            try:
  
                if len(list_of_tuples[item]) == 2:
                    value, status = list_of_tuples[item]
                    sensor = Sensor(value,status)
                else:
                    value,status,timestamp = list_of_tuples[item]
                    sensor = Sensor(value,status,timestamp)                 
                self.sensors.append(sensor)
                logger.info("Sensor added.")
            except Exception as e:
                logger.error("Failed to create sensor from tuple %s: %s", item, e)
                continue
                
    # This method should be called when a single sensor is added.    
    def add_sensor(self, sensor: Sensor):
        try:
            if not isinstance(sensor, Sensor):
                raise TypeError("Object must be a Sensor")

            self.sensors.append(sensor)
            logger.info("Sensor added.")

        except Exception as e:
            logging.error(f"Failed to add sensor: {e}")

    # Making sure that all sensors are valid.
    def get_valid_sensors(self):
        logger.warning("Invalid sensor ignored.")
        return [s for s in self.sensors if s.is_valid()]
    
    # Minimum value is taken from sensors list.
    def min_value(self):
        valid = self.get_valid_sensors()
        if not valid:
            return None
        return min(s.value for s in valid)

    # Maximum value is taken from senesors list.
    def max_value(self):
        valid = self.get_valid_sensors()
        if not valid:
            return None
        return max(s.value for s in valid)

    # Average value is calculated from valid sensors.
    def average_value(self):
        valid = self.get_valid_sensors()
        if not valid:
            return None
        return sum(s.value for s in valid) / len(valid)

    # Summary is printed with all aggregated values.      
    def summary(self):
        valid = self.get_valid_sensors()
        print("Amount of valid sensors: ", len(valid))
        if self.average_value() == None:
            return None
        else:
            print(f"Average value: {self.average_value():.1f}")
            print("Minimum value: ",self.min_value())
            print("Maximum value: ",self.max_value())
        logger.info(
                    "Amount of valid sensor: %s | Minimum value: %s | Maximum value: %s | Average value: %s",
                    len(valid),
                    self.min_value(),
                    self.max_value(),
                    self.average_value()
                    )
        
    # Sensors list is manipulated to fit in a dataframe        
    def to_dataframe(self):
        rows = [s.to_dict() for s in self.sensors]
        return pd.DataFrame(rows)
        


