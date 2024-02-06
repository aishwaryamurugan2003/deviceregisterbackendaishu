import os
from fastapi.testclient import TestClient
from main import app
import pytest
# from builder.query_inputs import *



@pytest.fixture(scope='module')
def client():
    with TestClient(app) as c:
        yield c
        
      
# # NOTE: POSITIVE TEST CASES DEVICE ROUTE


def test_create_wifi_group(client):
   data={
      "ssid": "KDONGLE_SG1",
      "password": "SG1@LKJIAE1"
   }
   res = client.post("/wifi",json=data,timeout=60)
   assert res.status_code == 200
   

   
def test_register_device(client):
   data = {
      "id": "NEWDEVICETEST",
      "mac_address": "string"
      }
   res = client.post("/register",json=data,timeout=60)
   assert res.status_code == 200   


def test_get_device(client):
   res = client.get("/device/?id=NEWDEVICETEST",timeout=60)
   assert res.status_code == 200
   
## NOTE: NEGATIVE TEST CASES DEVICE ROUTE
   
def test_get_device_duplicate(client):
   res = client.get("/device/?id=SG19999999",timeout=60)
   assert res.status_code == 400
   
def test_create_wifi_group_missing_data(client):
   data={
      "ssid": "KDONGLE_SG1",
   }
   res = client.post("/wifi",json=data,timeout=60)
   assert res.status_code == 422

####################### DO NOT REMOVE THIS LINE ################################
# NOTE: POSTIVE TEST CASES SENSOR ROUTE 

# adding sensor brand
def test_add_sensorBrand(client):
   res = client.post("/sensor/brand",json={"id":"TESTBRAND1","label":"pmsensor"},timeout=60)
   assert res.status_code == 200
   
# update sensor brand
def test_udpate_sensorBrand(client):
   res = client.put("/sensor/brand",json={"id":"TESTBRAND1","newId":"TESTBRAND2","label":"pmsensor"},timeout=60)
   assert res.status_code == 200
   
# adding sensor Group
def test_add_sensorGroup(client):
   res = client.post("/sensor/group",json={"id":"TESTGROUP1","label":"temp"},timeout=60)
   assert res.status_code == 200
   
# update sensor brand
def test_udpate_sensorGroup(client):
   res = client.put("/sensor/group",json={"id":"TESTGROUP1","newId":"TESTGROUP2","label":"pmsensor"},timeout=60)
   assert res.status_code == 200
   
#NOTE: POSTIVE TEST CASES GROUP ROUTE 

## add group 
def test_add_group_duplicate(client):
   data={
   "id": "G1330",
   "name": "trackiit",
   "status": 0,
   "server": "collocation.kaatru.org",
   "mqtt_topic": "prod/chn/sen",
   "db": "admin"  
   }
   res = client.post("/group",json=data,timeout=60)
   assert res.status_code == 200
   


   
def test_update_group(client):
   data={
      "id":"G1330",
      "name":"updated Name",
      "status":1
   }
   res = client.put('/group',json=data,timeout=60)
   assert res.status_code == 200
   
def test_getSpecific_group(client):
   res = client.get('/group/?id=G1330',timeout=60)
   assert res.status_code == 200
   
def test_delete_group(client):
   res = client.delete('/group/?id=G1330',timeout=60)
   assert res.status_code == 200
   
   
def test_getAllGroups_group(client):
   res = client.get('/group/all',timeout=60)
   assert res.status_code == 200
   
# NOTE: NEGATIVE TEST CASES SENSOR ROUTES

# adding duplicate entry for sensor brand which already exists 
def test_duplicate_sensorBrand(client):
   res = client.post("/sensor/brand",json={"id":"TESTBRAND2","label":"pmsensor"},timeout=60)
   assert res.status_code == 400

# adding duplicate entry for sensor brand which already exists 
def test_duplicate_sensorGroup(client):
   res = client.post("/sensor/group",json={"id":"TESTGROUP2","label":"pmsensor"},timeout=60)
   assert res.status_code == 400


# adding sensor brand without id field
def test_addSensorBrand_without_id(client):
   res = client.post("/sensor/brand",json={"label":"pmsensor"},timeout=60)
   print(res)
   assert res.status_code == 422
   
# update sensor Group with invalid id
def test_update_sensorGroup_invalidId(client):
   res = client.put("/sensor/group",json={"id":"TESTGROUP10","newId":"TESTGROUP2","label":"pmsensor"},timeout=60)
   assert res.status_code == 400
   
# update sensor Group with invalid id
def test_update_sensorBrand_invalidId(client):
   res = client.put("/sensor/brand",json={"id":"TESTBRAND10","newId":"TESTGROUP2","label":"pmsensor"},timeout=60)
   assert res.status_code == 400

# adding sensor group without id field
def test_addSensorBrand_without_id(client):
   res = client.post("/sensor/group",json={"label":"pmsensor"},timeout=60)
   print(res)
   assert res.status_code == 422

## adding group with same existing Group ID
def test_add_group(client):
   data={
   "id": "G10",
   "name": "trackiit",
   "status": True,
   "server": "collocation.kaatru.org",
   "mqtt_topic": "prod/chn/sen",
   "db": "admin"  
   }
   res = client.post("/group",json=data,timeout=60)
   assert res.status_code == 200
   
def test_add_group_duplicateID(client):
   data={
   "id": "G10",
   "name": "trackiit",
   "status": True,
   "server": "collocation.kaatru.org",
   "mqtt_topic": "prod/chn/sen",
   "db": "admin"  
   }
   res = client.post("/group",json=data,timeout=60)
   assert res.status_code == 400
   
def test_add_group_missingData(client):
   data={
   "id": "G100", 
   }
   res = client.post("/group",json=data,timeout=60)
   assert res.status_code == 422

def test_update_group_wrongID(client):
   data={
      "id":"G19999",
      "name":"updated Name",
      "status":1
   }
   res = client.put("/group",json=data,timeout=60)
   assert res.status_code == 400
   
   
#without group,wifi and sensor 

   
   




