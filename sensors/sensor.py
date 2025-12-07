from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class Sensor:

    def __init__(self, value: float, status: str = "OK", timestamp: datetime = None):
        try:
            if not isinstance(value, (float,int)):
                raise TypeError("Value must be a float")
            self.value = value
        except TypeError as e:
            logger.error(f"Please enter a float value for: {e}")
            raise

        valid_status = ["OK","OFFLINE","ERROR"]
        if status not in valid_status:  
            logger.error(f"Please enter a string value for: {status}")
            raise ValueError(f"Invalid status: {status}")
        self.status = status

        if type(timestamp) == datetime or timestamp == None:
            self.timestamp = timestamp or datetime.now() 
        elif isinstance(timestamp, str):
            try:
                self.timestamp = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
            except ValueError:
                logger.error("Wrong date and time entered for: %s",timestamp)     
                raise ValueError(f'Please enter a correct date and time') 
           
        else:
            logger.error("Wrong date and time entered for: %s", timestamp)  
            raise ValueError(f'Please enter a correct date and time')   

    def __str__(self):
        return (
            f"Sensor(value={self.value}, "
            f"status='{self.status}', "
            f"timestamp='{self.timestamp}')"
        )
    
    def is_valid(self):
        return self.status.upper() == "OK"	
    
    def to_dict(self):
        return {
        "value": self.value,
        "status": self.status,
        "timestamp": self.timestamp
        }