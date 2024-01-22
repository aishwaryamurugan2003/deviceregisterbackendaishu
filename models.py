from db import Base
from sqlalchemy import Column, String, DateTime, ARRAY, inspect ,Integer, TIMESTAMP
from datetime import datetime
from sqlalchemy.sql import func


def object_as_dict(obj):
    return {c.key: str(getattr(obj, c.key))
            for c in inspect(obj).mapper.column_attrs}


class Device(Base):
    __tablename__ = 'device'

    id = Column(String(50),primary_key=True,nullable=True)
    mac_address = Column(String(255))
    ts = Column(TIMESTAMP,nullable=False, server_default=func.now())
    # dashboards = Column(String(255))

class Group(Base):
    __tablename__ = 'devicegroup'

    id = Column(String(255), primary_key=True)
    name = Column(String(255))
    status = Column(String(255))
    server = Column(String(255))
    mqtt_topic = Column(String(255))
    database = Column(String(255))
    ts = Column(TIMESTAMP,nullable=False, server_default=func.now())

class Wifi(Base):
    __tablename__ = 'wifi'

    id = Column(Integer, primary_key=True,autoincrement=True)
    ssid = Column(String(255))
    password = Column(String(255))
    ts = Column(TIMESTAMP,nullable=False, server_default=func.now())
    
class Fact_device_group(Base):
    __tablename__ = 'fact_device_group'
    id = Column(Integer,primary_key=True,autoincrement=True)
    device_group = Column(String(255))
    device = Column(String(255))
    wifi = Column(String(255))
    ts = Column(TIMESTAMP,nullable=False, server_default=func.now())
    
class Sensor_groups(Base):
    __tablename__ = 'sensor_groups'

    id = Column(String(255),primary_key=True,nullable=True)
    label = Column(String(255))
    ts = Column(TIMESTAMP,nullable=False, server_default=func.now())
    brand = Column(String(255))
    
class Sensor_brands(Base):
    __tablename__ = 'sensor_brands'

    id = Column(String(255),primary_key=True,nullable=True)
    label = Column(String(255),primary_key=True)
    ts = Column(TIMESTAMP,nullable=False, server_default=func.now())
    
class Sensor_details(Base):
    __tablename__ = 'sensor_details'

    sensor_group = Column(String(255))
    device = Column(String(255))
    sensor_id = Column(String(255))
    ts = Column(TIMESTAMP,nullable=False, server_default=func.now())
    id=Column(Integer, primary_key=True , autoincrement=True)
    
    




