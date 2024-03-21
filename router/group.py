import textwrap
from fastapi import APIRouter , Body , Request , HTTPException , Depends , status
from schemas import CreateGroup , AddDeviceToGroup
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from db import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
import bcrypt
import json
from services.sql_factory import SQLFactory , SQLQuery
from datetime import datetime
from utils import form_generic_response , format_nested_dict


router = APIRouter(prefix="", tags=["group"])


@router.post("/group", response_description="created group")
async def addGroup(createGroup:CreateGroup,db: Session = Depends(get_db)):
    try:
        json_compatible_item_data = jsonable_encoder(createGroup)
        add_group = SQLQuery.ADD_GROUP
        group = SQLFactory.get_query(add_group,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(group, 1e8)))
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
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail="something Went Wrong")
    
@router.put("/group", response_description="update Group")
async def updateGroup(updateGroup:CreateGroup,db: Session = Depends(get_db)):
    try:
        json_compatible_item_data = jsonable_encoder(updateGroup)
        update = SQLQuery.UPDATE_GROUP
        update_group = SQLFactory.get_query(update,json_compatible_item_data)
        db_res = db.execute(text(textwrap.shorten(update_group, 1e8)))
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
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail="Something Went Wrong")
    
@router.delete("/group", response_description="delete Group")
async def deleteGroup(id:str,db: Session = Depends(get_db)):
    try:
        add_brand = SQLQuery.DELETE_GROUP
        wifi = SQLFactory.get_query(add_brand,{"id":id})
        db_res = db.execute(text(textwrap.shorten(wifi, 1e8)))
        if db_res.rowcount == 0 :
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Something Went Wrong")
        db.commit()
        return {"message":"deleted Successfully"}
    except HTTPException :
        raise
    except IntegrityError as e:
        error_message = str(e.orig)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=error_message)
    except Exception :
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail="Something Went Wrong")
    
@router.get("/group", response_description="Get specific Group")
async def getGroup(id:str,db: Session = Depends(get_db)):
    try:
        group_devices = SQLQuery.GET_GROUP
        group = SQLFactory.get_query(group_devices,{"id":id})
        db_res1 = db.execute(text(textwrap.shorten(group, 1e8)))
        rows1 = db_res1.fetchall()
        if(len(rows1) == 0):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Group with this ID does not exists")
        group_devices = SQLQuery.GET_GROUP_DEVICES
        devices = SQLFactory.get_query(group_devices,{"id":id})
        db_res2 = db.execute(text(textwrap.shorten(devices, 1e8)))
        rows2 = db_res2.fetchall()
        res1=format_nested_dict(rows1,db_res1)
        res2=format_nested_dict(rows2,db_res2)
        devices = [row['device'] for row in res2]
        data={
            "group":res1,
            "devices":devices
        }
        return data
    except HTTPException :
        raise
    except IntegrityError as e:
        error_message = str(e.orig)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=error_message)
    except Exception as e:
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)

@router.get("/group/all", response_description="get all Groups")
async def getAllGroups(db: Session = Depends(get_db)):
    try:
        all_groups = SQLQuery.ALL_GROUPS
        get_groups = SQLFactory.get_query(all_groups,None)
        db_res = db.execute(text(textwrap.shorten(get_groups, 1e8)))
        rows = db_res.fetchall()
        res=format_nested_dict(rows,db_res)
        return res
    except HTTPException :
        raise
    except IntegrityError as e:
        error_message = str(e.orig)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=error_message)
    except Exception :
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
@router.post("/group/device", response_description="add device to group")
async def addGroup(deviceGroup:AddDeviceToGroup,db: Session = Depends(get_db)):
    try:
        json_compatible_item_data = jsonable_encoder(deviceGroup)
        for i in json_compatible_item_data['devices']:
            input={
                "group":json_compatible_item_data['id'],
                "id":i
            }
            add_group = SQLQuery.ADD_FACT_GROUP_DEVICE
            group = SQLFactory.get_query(add_group,input)
            db_res = db.execute(text(textwrap.shorten(group, 1e8)))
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
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail="something Went Wrong")