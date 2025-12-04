from datetime import datetime

class Sensor:
    def __init__(self, value: float, status: str = "OK", timestamp: datetime = None):
        self.value = value
        self.status = status
        self.timestamp = timestamp or datetime.now() 

    def __str__(self):
        return (
            f"Sensor(value={self.value}, "
            f"status='{self.status}', "
            f"timestamp='{self.timestamp}')"
        )
    
    def is_valid(self):
        return self.status.upper() == "OK"	

    