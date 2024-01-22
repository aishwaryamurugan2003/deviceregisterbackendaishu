import enum
import time

from sqlalchemy import ARRAY


class SQLQuery(enum.Enum):
    ADD_DEVICE = 'add_device',
    IS_DEVICE_EXISTS = 'get_device',
    ADD_WIFI = 'add_wifi',
    ALL_GROUPS="all_groups",
    ADD_GROUP = 'add_group',
    GET_GROUP = 'get_group',
    UPDATE_GROUP="update_group",
    DELETE_GROUP="delete_group",
    ADD_SENSORS = 'add_sensors',
    GET_DEVICE = 'get_device',
    ADD_SENSOR_BRAND = "add_brand",
    GET_LATEST_SENSOR_DATA="latest_sensor_data",
    ADD_FACT_GROUP_DEVICE="add_fact_group",
    UPDATE_SENSOR_BRAND = "update_brand",
    DELETE_BRAND = "delete_brand",
    ADD_SENSOR_GROUP = "add_sensor_group",
    UPDATE_SENSOR_GROUP = "update_sensor_group",
    DELETE_SENSOR_GROUP = "delete_sensor_group",


class SQLFactory:
    @staticmethod
    def get_query(q: SQLQuery, data):
        if q == SQLQuery.ADD_DEVICE:
            fields = ["id", "mac_address"]
            values = [data.get(field, None) for field in fields]
            print(values)
            quoted_values = [f'"{value}"' if isinstance(value, str) else "NULL" for value in values]
            values_str = ', '.join(quoted_values)
            return f"""
            INSERT INTO device (id , mac_address) values ({values_str})
            """
        elif q == SQLQuery.ADD_WIFI:
            fields = ["ssid","password"]
            values = [data.get(field, None) for field in fields]
            quoted_values = [f'"{value}"' if isinstance(value, str) else "NULL" for value in values]
            values_str = ', '.join(quoted_values)
            return f"""
            INSERT INTO wifi (ssid , password) values ({values_str})
            """
        elif q == SQLQuery.ADD_GROUP:
            fields = ["id","name","status","server","mqtt_topic","db"]
            values = [data.get(field, None) for field in fields]
            quoted_values = [
                f'"{value}"' if isinstance(value, str) else
                str(value) if isinstance(value, bool) else
                "NULL"
                for value in values
            ]
            values_str = ', '.join(quoted_values)
            return f"""
            INSERT INTO device_group (id , name,status,server,mqtt_topic,db) values ({values_str})
            """
        elif q == SQLQuery.UPDATE_GROUP:
            return f"""
            update device_group set name='{data.get('name')}',status={data.get('status')},server='{data.get('server')}',mqtt_topic='{data.get('mqtt_topic')}',db='{data.get('db')}' where id = '{data.get('id')}'
            """
        elif q == SQLQuery.ALL_GROUPS:
            return f"""
            SELECT * FROM  device_group 
            """
        elif q == SQLQuery.GET_GROUP:
            return f"""
            select * from device_group where id = '{data.get('id')}'
            """
        elif q == SQLQuery.DELETE_GROUP:
            print(data)
            return f"""
            delete from device_group where id = '{data.get('id')}'
            """
        elif q == SQLQuery.IS_DEVICE_EXISTS:
            
            id = data.get('id')
            return f"""
            SELECT * FROM device where id = "{str(id)}"
            """
        elif q == SQLQuery.ADD_SENSORS:
            print(data)
            fields = ["sensor_group" , "device", "sensor_id"]
            ts=time.time()*1000
            values = [data.get(field, None) for field in fields]
            quoted_values = [f'"{value}"' if isinstance(value, str) else "NULL" for value in values]
            values_str = ', '.join(quoted_values)
            return f"""
            INSERT INTO sensor_details (sensor_group, device, id,ts)
            SELECT 
                id,
                '{(data.get('id'))}',
                '{data.get('value')}',
                {ts}
            FROM sensor_groups 
            where label = '{data.get('sensor_group')}'
            """
        elif q == SQLQuery.GET_DEVICE:
            return f"""
            WITH LatestSensor AS (
            SELECT
                fc.id,
                ROW_NUMBER() OVER (PARTITION BY fc.sensor_group ORDER BY fc.created_at DESC) AS row_num
            FROM
                sensor_details fc
            WHERE
                fc.device = 'S22'
            )
            SELECT
                sd.* , d.* , g.*
            FROM
                sensor_details sd
            INNER JOIN
                LatestSensor ls ON ls.id = sd.id AND ls.row_num = 1
            INNER JOIN
                device as d on d.id = "S22";
            INNER JOIN 
                fact_device_group as g on g.device = "S22"
            INNER JOIN 
                group as gr on gr.id = g.group
            """
        elif q == SQLQuery.GET_LATEST_SENSOR_DATA:
            return f"""
            WITH LatestSensor AS (
            SELECT
                fc.id,
                ROW_NUMBER() OVER (PARTITION BY fc.sensor_group ORDER BY fc.created_at DESC) AS row_num
            FROM
                sensor_details fc
            WHERE
                fc.device = 'S22'
            )
            SELECT
                sd.* ,
            FROM
                sensor_details sd
            INNER JOIN
                LatestSensor ls ON ls.id = sd.id AND ls.row_num = 1
            """
        elif q == SQLQuery.ADD_FACT_GROUP_DEVICE:
            print(data['group'])
            group_value = data.get('group') if data.get('group') is not None else 'NULL'
            wifi_value = data.get('wifi') if data.get('wifi') is not None else 'NULL'
            return f"""
            INSERT INTO fact_device_group (wifi,device,device_group) 
                VALUES ({wifi_value},'{data.get('id')}','{group_value}')
            """
        elif q == SQLQuery.ADD_SENSOR_BRAND:
            return f"""
            INSERT INTO sensor_brands (id,label) values ('{data.get('id')}','{data.get('label')}')
            """
        elif q == SQLQuery.UPDATE_SENSOR_BRAND:
            return f"""
            UPDATE sensor_brands 
            SET id = '{data.get('newId')}', label = '{data.get('label')}'
            where id = '{data.get('id')}'
            """
        elif q == SQLQuery.ADD_SENSOR_GROUP:
            return f"""
            INSERT INTO sensor_groups (id, label)
            values (
            '{data.get('id')}',
            '{data.get('label')}')
            """
        elif q == SQLQuery.UPDATE_SENSOR_GROUP:
            return f"""
            UPDATE sensor_groups
            SET id = '{data.get('newId')}', label = '{data.get('label')}'
            where id = '{data.get('id')}'
            """
        elif q == SQLQuery.DET_OUT_SPECIFIC:
            return f"""
            SELECT
                do.price AS 'det_out.price',
                do.ppml AS 'det_out.ppml',
                do.ed AS 'det_out.ed',
                do.md AS 'det_out.md',
                do.batch_code AS 'det_out.bc',
                do.second_code AS 'det_out.sc',
                di.price AS 'det_in.price',
                di.ppml AS 'det_in.ppml',
                di.ed AS 'det_in.ed',
                di.md AS 'det_in.md',
                di.batch_code AS 'det_in.bc',
                di.second_code AS 'det_in.sc'
            FROM
                fact_det_out f
            JOIN
                detection_output do ON do.id = f.det_out
            JOIN
                container con ON con.id = f.container
            JOIN
                fact_cam cam ON cam.id = con.cam 
            JOIN
                detection_input di ON di.id = cam.det_in
            WHERE
                f.det_out = {kwargs.get('det_out_id')};
            """

        elif q == SQLQuery.DROPDOWN_CONFIG:
            return f"""
            SELECT
                a.id AS 'application.id',
                a.label AS 'application.label'
            FROM 
                application a
            UNION ALL
            SELECT
                c.id AS 'camera.id',
                c.label AS 'camera.label'
            FROM 
                camera c
            UNION ALL
            SELECT
                l.id AS 'line_number.id',
                l.label AS 'line_number.label'
            FROM
                line l
            UNION ALL
            SELECT
                rr.id AS 'reason_for_rejection.id',
                rr.label AS 'reason_for_rejection.label'
            FROM
                rejection_reason rr;
            """

        elif q == SQLQuery.LATEST_DETECTION_INPUT:
            return f"""
            SELECT
                di.*
            FROM
                fact_cam fc
            RIGHT JOIN
                detection_input di ON di.id = fc.det_in
            WHERE
                fc.cam = {kwargs.get('cam')}
            ORDER BY
                fc.id DESC
            LIMIT 1;
            """
