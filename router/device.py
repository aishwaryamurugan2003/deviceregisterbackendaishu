import textwrap
from fastapi import APIRouter , Body , Request , HTTPException , Depends , status
from schemas import DeviceRegister , Wifi
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from db import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
import bcrypt
from services.sql_factory import SQLFactory , SQLQuery
from utils import form_generic_response , format_nested_dict


router = APIRouter()

# def get_collection_users(request: Request):
#   return request.app.database["users"]

@router.post('/wifi',response_description="wifi has been created")
async def createWifi(wifi:Wifi,db: Session = Depends(get_db)):
    try:
        json_compatible_item_data = jsonable_encoder(wifi)
        print(json_compatible_item_data)
        add_wifi = SQLQuery.ADD_WIFI
        wifi = SQLFactory.get_query(add_wifi,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(wifi, 1e8)))
        db.commit()
        return {"message":"wifi added Successfully"}
    except HTTPException :
        raise
    except Exception :
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
        

@router.post("/register", response_description="User has added to Database")
async def addDevice(device:DeviceRegister,db: Session = Depends(get_db)):
    try:
        json_compatible_item_data = jsonable_encoder(device)
        check_device = SQLQuery.IS_DEVICE_EXISTS
        is_device_exists = SQLFactory.get_query(check_device,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(is_device_exists, 1e8))).first()
        if(db_res!=None):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Device with this ID  Already Exists")
        add_device = SQLQuery.ADD_DEVICE
        device = SQLFactory.get_query(add_device,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(device, 1e8)))
        sensors_labels = list(json_compatible_item_data.get('sensors'))
        db.commit()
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
            db.commit()
        add_fact_group_device = SQLQuery.ADD_FACT_GROUP_DEVICE
        fact_group = SQLFactory.get_query(add_fact_group_device,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(fact_group, 1e8)))
        db.commit()
        return json_compatible_item_data
    except HTTPException :
        raise
    except Exception :
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
