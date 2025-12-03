# Updated router/device.py with device_name and location fields supported

import textwrap
from fastapi import APIRouter , Body , Request , HTTPException , Depends , status
from schemas import DeviceRegister , Wifi
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from db import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError,ProgrammingError
import bcrypt
from services.sql_factory import SQLFactory , SQLQuery
from utils import form_generic_response , format_nested_dict

router = APIRouter(prefix="", tags=["device"])

@router.get('/device',response_description="get specific device")
async def get_device(id:str,db: Session = Depends(get_db)):
    try:
        check_device = SQLQuery.IS_DEVICE_EXISTS

        is_device_exists = SQLFactory.get_query(check_device,{"id":id})
        db_res = db.execute(text(textwrap.shorten(is_device_exists, 1e8))).first()
        if(db_res==None):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Device with this ID Does not Exists")

        get_device = SQLQuery.GET_META_DATA
        device = SQLFactory.get_query(get_device,{"id":id})
        db_res1 = db.execute(text(device))

        rows1 = db_res1.fetchall()

        get_sensors = SQLQuery.GET_LATEST_SENSOR_DATA
        device_sensors = SQLFactory.get_query(get_sensors,{"id":id})
        db_res2 = db.execute(text(textwrap.shorten(device_sensors, 1e8)))
        rows2 = db_res2.fetchall()

        res1 = format_nested_dict(rows1,db_res1)
        res2 = format_nested_dict(rows2,db_res2)

        data={
            "device":res1,
            "sensors":res2
        }
        return data

    except HTTPException :
        raise
    except ProgrammingError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=str(e.orig))
    except IntegrityError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=str(e.orig))
    except Exception as e:
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)


@router.post("/register", response_description="Device Registration")
async def addDevice(device: DeviceRegister, db: Session = Depends(get_db)):
    try:
        json_data = jsonable_encoder(device)
        json_data["device_name"] = device.device_name
        json_data["lat"] = device.location.lat
        json_data["long"] = device.location.long

        # Check existing
        check_sql = SQLFactory.get_query(SQLQuery.IS_DEVICE_EXISTS, json_data)
        db_res = db.execute(text(check_sql)).first()
        if db_res:
            raise HTTPException(400, "Device already exists")

        # Insert device
        insert_sql = SQLFactory.get_query(SQLQuery.ADD_DEVICE, json_data)
        db.execute(text(insert_sql))

        # Insert sensors
        if json_data.get("sensors"):
            for label, value in json_data["sensors"].items():
                if value is None:
                    continue
                temp = {
                    "sensor_group": label,
                    "value": value,
                    "id": json_data["id"]
                }
                sensor_sql = SQLFactory.get_query(SQLQuery.ADD_SENSORS, temp)
                db.execute(text(sensor_sql))

        # Insert group relation
        group_sql = SQLFactory.get_query(SQLQuery.ADD_FACT_GROUP_DEVICE, json_data)
        db.execute(text(group_sql))

        db.commit()
        return json_data

    except Exception as e:
        db.rollback()
        raise e


@router.put("/register", response_description="Device Updated")
async def updateDevice(device: DeviceRegister, db: Session = Depends(get_db)):
    try:
        json_data = jsonable_encoder(device)
        json_data["device_name"] = device.device_name
        json_data["lat"] = device.location.lat
        json_data["long"] = device.location.long

        # Check existing
        check_sql = SQLFactory.get_query(SQLQuery.IS_DEVICE_EXISTS, json_data)
        db_res = db.execute(text(check_sql)).first()
        if not db_res:
            raise HTTPException(400, "Device does not exist")

        # UPSERT device
        upsert_sql = SQLFactory.get_query(SQLQuery.ADD_DEVICE, json_data)
        db.execute(text(upsert_sql))

        # Update sensors
        if json_data.get("sensors"):
            for label, value in json_data["sensors"].items():
                if value is None:
                    continue
                temp = {
                    "sensor_group": label,
                    "value": value,
                    "id": json_data["id"]
                }
                sensor_sql = SQLFactory.get_query(SQLQuery.ADD_SENSORS, temp)
                db.execute(text(sensor_sql))

        # Update group relation
        group_sql = SQLFactory.get_query(SQLQuery.ADD_FACT_GROUP_DEVICE, json_data)
        db.execute(text(group_sql))

        db.commit()
        return json_data

    except Exception as e:
        db.rollback()
        raise e
