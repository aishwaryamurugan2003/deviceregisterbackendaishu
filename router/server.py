import textwrap
from fastapi import APIRouter , Body , Request , HTTPException , Depends , status
from schemas import NodeServer
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from db import get_db
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import text
import bcrypt
from services.sql_factory import SQLFactory , SQLQuery
from utils import form_generic_response , format_nested_dict


router = APIRouter(prefix="", tags=["servers"])


@router.post("/server", response_description="added node server")
async def addNodeServer(node_server:NodeServer,db: Session = Depends(get_db)):
    try:
        json_compatible_item_data = jsonable_encoder(node_server)
        get_last_id = SQLQuery.GET_LAST_NODE_ID
        print(get_last_id);
        wifi = SQLFactory.get_query(get_last_id,{})
        db_res = db.execute(text(textwrap.shorten(wifi, 1e8)))
        new_id=""
        if db_res.rowcount == 0 :
            new_id = "NR1"
        else:
            # print(db_res.fetchone()[0])
            last_id=db_res.fetchone()[0]
            print(last_id)
            if(last_id=="NULL"):
                new_id = 'NR1'
            else:
                id_num=last_id.split('NR')[1]
                new_id="NR"+str(int(id_num)+1)
        add_brand = SQLQuery.ADD_NODE_SERVER
        wifi = SQLFactory.get_query(add_brand,{"id":new_id,"server":json_compatible_item_data['server']})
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



@router.get("/server", response_description="get all servers ")
async def getAllServers(db: Session = Depends(get_db)):
    try:
        get_wifi = SQLQuery.GET_ALL_SERVERS
        node_servers = SQLFactory.get_query(get_wifi,{})
        db_res = db.execute(text(textwrap.shorten(node_servers, 1e8)))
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
    
@router.put("/server", response_description="update node server")
async def updateNodeServer(nodeId:str,node_server:NodeServer,db: Session = Depends(get_db)):
    try:
        json_compatible_item_data = jsonable_encoder(node_server)
        update_node_server = SQLQuery.UPDATE_NODE_SERVER
        wifi = SQLFactory.get_query(update_node_server,{"id":nodeId,"server":json_compatible_item_data['server']})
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
    
@router.get("/verify/device", response_description="verify device with server")
async def addNodeServer(deviceId:str,nodeRed:str,db: Session = Depends(get_db)):
    try:
        get_node_server = SQLQuery.VERIFY_NODE_SERVER
        node_server = SQLFactory.get_query(get_node_server,{"id":deviceId,"server":nodeRed})
        db_res = db.execute(text(textwrap.shorten(node_server, 1e8)))
        if db_res.rowcount == 0 :
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Please check if device or nodered is registered")
        if(nodeRed!=db_res.fetchone()[3]):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Device is not having access to this server")
        return {"message":"valid server"}
    except HTTPException :
        raise
    except IntegrityError as e:
        error_message = str(e.orig)
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=error_message)
    except Exception :
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)

    
