from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field

class Wifi(BaseModel):
    ssid: str
    password: str
    
class CreateGroup(BaseModel):
    id: str
    name:Optional[str] = None
    status: bool
    server:Optional[str] = None
    mqtt_topic:Optional[str] = None
    db:Optional[str] = None   

 
    
class Sensors(BaseModel):
    Accelerometer : Optional[str] = None
    Gyroscope : Optional[str] = None
    Sunlight : Optional[str] = None
    ADP : Optional[str] = None
    ANT : Optional[str] = None
    DBT : Optional[str] = None
    Dongle : Optional[str] = None
    Fan : Optional[str] = None
    PM_DF_Robot : Optional[str] = None
    PM_SEN_55 : Optional[str] = None
    Power_Module : Optional[str] = None
    UPS : Optional[str] = None
    Mobile_Board : Optional[str] = None
    Stationary_Board : Optional[str] = None
    Left_Mirror_Board : Optional[str] = None

class Location(BaseModel):
    lat: float
    long: float
    
     
class DeviceRegister(BaseModel):
    id: str
    wifi : Optional[int] = None
    group: Optional[str] = None
    mac_address: str
    device_name: str                 
    location: Location 
    sensors: Optional[Sensors] = None
    
class SensorBrand(BaseModel):
    id: str
    label: str

class NodeServer(BaseModel):
    server: str
        
class SensorGroup(BaseModel):
    id:str
    label:str   

class UpdateSensorGroup(BaseModel):
    id: str
    newId: Optional[str] = None
    label:Optional[str] = None
    
class AddDeviceToGroup(BaseModel):
    id:str
    devices:list[str] 
       



