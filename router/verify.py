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


router = APIRouter()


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

    
