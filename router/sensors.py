import textwrap
from fastapi import APIRouter , Body , Request , HTTPException , Depends , status
from schemas import SensorBrand , SensorGroup , UpdateSensorGroup
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from db import get_db
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import text
import bcrypt
from services.sql_factory import SQLFactory , SQLQuery
from utils import form_generic_response , format_nested_dict


router = APIRouter()


@router.post("/sensor/brand", response_description="added Sensor Brand")
async def addSensorBrand(sensor_brand:SensorBrand,db: Session = Depends(get_db)):
    try:
        print(sensor_brand)
        json_compatible_item_data = jsonable_encoder(sensor_brand)
        add_brand = SQLQuery.ADD_SENSOR_BRAND
        wifi = SQLFactory.get_query(add_brand,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(wifi, 1e8)))
        if db_res.rowcount == 0 :
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Something Went Wrong")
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


    
@router.put("/sensor/brand", response_description="update Sensor Brand")
async def updateSensorBrand(update_sensor_brand:UpdateSensorGroup,db: Session = Depends(get_db)):
    try:
        json_compatible_item_data = jsonable_encoder(update_sensor_brand)
        update_brand = SQLQuery.UPDATE_SENSOR_BRAND
        wifi = SQLFactory.get_query(update_brand,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(wifi, 1e8)))
        if db_res.rowcount == 0 :
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Something Went Wrong")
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
    
@router.post("/sensor/group", response_description="added Sensor Group")
async def addSensorGroup(sensor_brand:SensorGroup,db: Session = Depends(get_db)):
    try:
        json_compatible_item_data = jsonable_encoder(sensor_brand)
        add_brand = SQLQuery.ADD_SENSOR_GROUP
        wifi = SQLFactory.get_query(add_brand,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(wifi, 1e8)))
        if db_res.rowcount == 0 :
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Something Went Wrong")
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
    
@router.put("/sensor/group", response_description="deleted Sensor Group")
async def deleteSensorGroup(update_sensor_brand:UpdateSensorGroup,db: Session = Depends(get_db)):
    try:
        json_compatible_item_data = jsonable_encoder(update_sensor_brand)
        update_brand = SQLQuery.UPDATE_SENSOR_GROUP
        wifi = SQLFactory.get_query(update_brand,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(wifi, 1e8)))
        if db_res.rowcount == 0 :
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Something Went Wrong")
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
    
