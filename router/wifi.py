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


router = APIRouter(prefix="", tags=["Wifi"])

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
    except IntegrityError as e:
        error_message = str(e.orig)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=error_message)
    except Exception :
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@router.get('/wifi',response_description="get all wifi creds")
async def get_all_wifi(db: Session = Depends(get_db)):
    try:
        get_wifi = SQLQuery.GET_ALL_WIFI
        wifi = SQLFactory.get_query(get_wifi,{})
        db_res = db.execute(text(textwrap.shorten(wifi, 1e8)))
        rows = db_res.fetchall()
        res = format_nested_dict(rows,db_res)
        return res
    except HTTPException :
        raise
    except IntegrityError as e:
        error_message = str(e.orig)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=error_message)
    except Exception :
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)