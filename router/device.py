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
        db_res1 = db.execute(text(textwrap.shorten(device, 1e8)))
        rows1 = db_res1.fetchall()
        # if(len(rows1) == 0):
        #     raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Device with this ID  does not Exists")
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
        error_message = str(e.orig)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=error_message)
    except IntegrityError as e:
        error_message = str(e.orig)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=error_message)
    except Exception as e:
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
        

@router.post("/register", response_description="Device Registration")
async def addDevice(device:DeviceRegister,db: Session = Depends(get_db)):
    try:
        json_compatible_item_data = jsonable_encoder(device)
        print(json_compatible_item_data)
        check_device = SQLQuery.IS_DEVICE_EXISTS
        is_device_exists = SQLFactory.get_query(check_device,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(is_device_exists, 1e8))).first()
        if(db_res!=None):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Device with this ID  Already Exists")
        add_device = SQLQuery.ADD_DEVICE
        device = SQLFactory.get_query(add_device,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(device, 1e8)))
        if(json_compatible_item_data['sensors'] is not None):
            sensors_labels = list(json_compatible_item_data.get('sensors'))
            for i in sensors_labels : 
                if(json_compatible_item_data['sensors'][i] is None):
                    continue
                data = {}
                print(json_compatible_item_data['sensors'][i])
                data['sensor_group']=i
                data['value']=json_compatible_item_data['sensors'][i]
                data['id']=json_compatible_item_data['id']
                add_sensors = SQLQuery.ADD_SENSORS
                wifi = SQLFactory.get_query(add_sensors,data)
                db_res = db.execute(text(textwrap.shorten(wifi, 1e8)))
        add_fact_group_device = SQLQuery.ADD_FACT_GROUP_DEVICE
        fact_group = SQLFactory.get_query(add_fact_group_device,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(fact_group, 1e8)))
        db.commit()
        return json_compatible_item_data
    except HTTPException :
        raise
    except IntegrityError as e:
        error_message = str(e.orig)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=error_message)
    except Exception :
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@router.put("/register", response_description="User has added to Database")
async def addDevice(device:DeviceRegister,db: Session = Depends(get_db)):
    try:
        json_compatible_item_data = jsonable_encoder(device)
        print(json_compatible_item_data)
        check_device = SQLQuery.IS_DEVICE_EXISTS
        is_device_exists = SQLFactory.get_query(check_device,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(is_device_exists, 1e8))).first()
        if(db_res==None):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Device does not exists with this ID")
        if(json_compatible_item_data['sensors'] is not None):
            sensors_labels = list(json_compatible_item_data.get('sensors'))
            for i in sensors_labels : 
                if(json_compatible_item_data['sensors'][i] is None):
                    continue
                data = {}
                print(json_compatible_item_data['sensors'][i])
                data['sensor_group']=i
                data['value']=json_compatible_item_data['sensors'][i]
                data['id']=json_compatible_item_data['id']
                add_sensors = SQLQuery.ADD_SENSORS
                wifi = SQLFactory.get_query(add_sensors,data)
                db_res = db.execute(text(textwrap.shorten(wifi, 1e8)))
        add_fact_group_device = SQLQuery.ADD_FACT_GROUP_DEVICE
        fact_group = SQLFactory.get_query(add_fact_group_device,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(fact_group, 1e8)))
        db.commit()
        return json_compatible_item_data
    except HTTPException :
        raise
    except IntegrityError as e:
        error_message = str(e.orig)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=error_message)
    except Exception :
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
