import textwrap
from fastapi import APIRouter , Body , Request , HTTPException , Depends , status
from schemas import CreateGroup
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from db import get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
import bcrypt
import json
from services.sql_factory import SQLFactory , SQLQuery
from datetime import datetime
from utils import form_generic_response , format_nested_dict


router = APIRouter()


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
    except Exception :
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail="something Went Wrong")
    
@router.put("/group", response_description="update Sensor Brand")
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
    except Exception :
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail="Something Went Wrong")
    
@router.delete("/group", response_description="delete Sensor Group")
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
    except Exception :
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail="Something Went Wrong")
    
@router.get("/group", response_description="deleted Sensor Group")
async def getGroup(id:str,db: Session = Depends(get_db)):
    try:
        update_brand = SQLQuery.GET_GROUP
        wifi = SQLFactory.get_query(update_brand,{"id":id})
        db_res = db.execute(text(textwrap.shorten(wifi, 1e8)))
        row = db_res.fetchone()
        if row:
            columns = db_res.keys()
            json_object = {column: getattr(row, column) for column in columns}
            for key, value in json_object.items():
                if isinstance(value, datetime):
                    json_object[key] = value.strftime("%Y-%m-%d %H:%M:%S")
            print(json.dumps(json_object, indent=2))
        db.commit()
        return json_object
    except HTTPException :
        raise
    except Exception :
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)

@router.get("/group/all", response_description="get all Groups")
async def getGroup(db: Session = Depends(get_db)):
    try:
        all_groups = SQLQuery.ALL_GROUPS
        get_groups = SQLFactory.get_query(all_groups,None)
        db_res = db.execute(text(textwrap.shorten(get_groups, 1e8)))
        rows = db_res.fetchall()
        groups = []
        for row in rows:
            columns = db_res.keys()
            json_object = {column: getattr(row, column) for column in columns}
            for key, value in json_object.items():
                if isinstance(value, datetime):
                    json_object[key] = value.strftime("%Y-%m-%d %H:%M:%S")
            groups.append(json_object)
        db.commit()
        return groups
    except HTTPException :
        raise
    except Exception :
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
