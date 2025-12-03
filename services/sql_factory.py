import enum
import time

from sqlalchemy import ARRAY


class SQLQuery(enum.Enum):
    ADD_DEVICE = 'add_device',
    GET_DEVICE='get_device',
    GET_META_DATA='get_meta_device',
    GET_GROUP_DEVICES='get_group_devices',
    IS_DEVICE_EXISTS = 'is_device_device',
    ADD_WIFI = 'add_wifi',
    GET_ALL_WIFI='get_all_wifi'
    ALL_GROUPS="all_groups",
    ADD_GROUP = 'add_group',
    GET_GROUP = 'get_group',
    UPDATE_GROUP="update_group",
    DELETE_GROUP="delete_group",
    ADD_SENSORS = 'add_sensors',
    ADD_SENSOR_BRAND = "add_brand",
    GET_LATEST_SENSOR_DATA="latest_sensor_data",
    ADD_FACT_GROUP_DEVICE="add_fact_group",
    UPDATE_SENSOR_BRAND = "update_brand",
    DELETE_BRAND = "delete_brand",
    ADD_SENSOR_GROUP = "add_sensor_group",
    UPDATE_SENSOR_GROUP = "update_sensor_group",
    DELETE_SENSOR_GROUP = "delete_sensor_group", 
    ADD_DEVICE_TOGROUP = 'add_device_toGroup',
    ADD_NODE_SERVER = 'create_node_server',
    UPDATE_NODE_SERVER = 'update_node_server',
    GET_LAST_NODE_ID = 'get_last_node_id',
    GET_ALL_SERVERS = 'get_all_servers',
    VERIFY_NODE_SERVER = 'get_node_server',
    GET_ALL_SENSOR_BRANDS = 'get_all_sensor_brands',
    GET_ALL_SENSOR_GROUPS = 'get_all_sensor_groups'


class SQLFactory:
    @staticmethod
    def get_query(q: SQLQuery, data):
        if q == SQLQuery.ADD_DEVICE:
            # fields expected: id, mac_address, device_name, lat, long
            def sql_val(v):
                if v is None:
                    return "NULL"
                if isinstance(v, (int, float)):
                    return str(v)
                # escape single quotes in strings
                return "'" + str(v).replace("'", "''") + "'"

            id_val = sql_val(data.get("id"))
            mac_val = sql_val(data.get("mac_address"))
            name_val = sql_val(data.get("device_name"))
            lat_val = sql_val(data.get("lat"))
            long_val = sql_val(data.get("long"))

            # INSERT with ON DUPLICATE KEY UPDATE to act as upsert
            return f"""
            INSERT INTO device (`id`, `mac_address`, `device_name`, `lat`, `long`)
            VALUES ({id_val}, {mac_val}, {name_val}, {lat_val}, {long_val})
            ON DUPLICATE KEY UPDATE
                device_name = {name_val},
                lat = {lat_val},
                `long` = {long_val};
            """

        elif q == SQLQuery.GET_ALL_WIFI:
            return f"""
            select * from wifi ;
            """
        elif q == SQLQuery.GET_ALL_SERVERS:
            return f"""
            select * from node_server ;
            """
        elif q == SQLQuery.GET_ALL_SENSOR_BRANDS:
            return f"""
            select * from sensor_brands ;
            """
        elif q == SQLQuery.GET_ALL_SENSOR_GROUPS:
            return f"""
            select * from sensor_groups ;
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
            update device_group set name='{data.get('name')}',status={0 if data.get('status') is None else data.get('status')},server='{data.get('server')}',mqtt_topic='{data.get('mqtt_topic')}',db='{data.get('db')}' where id = '{data.get('id')}'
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
        elif q == SQLQuery.ADD_DEVICE_TOGROUP:
            print(data)
            return f"""
            insert into ()
            """
        elif q == SQLQuery.IS_DEVICE_EXISTS:
            
            id = data.get('id')
            return f"""
            SELECT * FROM device where id = "{str(id)}"
            """
        elif q == SQLQuery.ADD_SENSORS:
            print(data)
            fields = ["sensor_group" , "device", "sensor_id"]
            values = [data.get(field, None) for field in fields]
            quoted_values = [f'"{value}"' if isinstance(value, str) else "NULL" for value in values]
            values_str = ', '.join(quoted_values)
            return f"""
            INSERT INTO sensor_details (sensor_group, device, sensor_id)
            SELECT 
                id,
                '{(data.get('id'))}',
                '{data.get('value')}'
            FROM sensor_groups 
            where label = '{data.get('sensor_group')}'
            """
        elif q == SQLQuery.GET_GROUP_DEVICES:
            return f"""
            WITH GroupDevices AS (
            SELECT
                g.*,
                ROW_NUMBER() OVER (PARTITION BY g.device ORDER BY g.ts DESC) AS row_num
            FROM
                fact_device_group g
            )
            SELECT 
                fd.device
            FROM
                fact_device_group fd
            INNER JOIN
                GroupDevices ls ON ls.id = fd.id
            WHERE 
                ls.row_num = 1
                AND fd.device_group = '{data.get('id')}';
            """
        elif q == SQLQuery.GET_META_DATA:
            return f"""
            WITH LatestSensor AS (
                SELECT
                    fc.id,
                    ROW_NUMBER() OVER (PARTITION BY fc.sensor_group ORDER BY fc.ts DESC) AS row_num
                FROM
                    sensor_details fc
                WHERE
                    fc.device = '{data.get('id')}'
            ),
            LatestGroup AS (
                SELECT
                    lg.*,
                    ROW_NUMBER() OVER (ORDER BY lg.ts DESC) AS row_num
                FROM
                    fact_device_group lg
                WHERE
                    lg.device = '{data.get('id')}'
            )
            SELECT 
                lg.device_group,
                lg.device,
                d.device_name,
                d.lat,
                d.`long` AS longitude,
                w.ssid,
                w.password
            FROM
                sensor_details sd
            INNER JOIN
                LatestGroup lg ON lg.device = sd.device AND lg.row_num = 1
            INNER JOIN
                LatestSensor ls ON ls.id = sd.id AND ls.row_num = 1
            LEFT JOIN
                wifi w ON w.id = lg.wifi
            LEFT JOIN
                device d ON d.id = lg.device
            LIMIT 1
            """
        elif q == SQLQuery.VERIFY_NODE_SERVER:
            return f"""
            WITH LatestGroup AS (
            SELECT
                lg.*,
                ROW_NUMBER() OVER (ORDER BY lg.ts DESC) AS row_num
            FROM
                fact_device_group lg
            WHERE
                lg.device = '{data.get('id')}'
            )
            SELECT 
                sd.*
            FROM
                device_group sd
            INNER JOIN
                LatestGroup lg ON lg.device_group = sd.id AND lg.row_num = 1
            LIMIT 1 
            """
        elif q == SQLQuery.GET_LATEST_SENSOR_DATA:
            return f"""
            WITH LatestSensor AS (
            SELECT
                fc.id,
                ROW_NUMBER() OVER (PARTITION BY fc.sensor_group ORDER BY fc.ts DESC) AS row_num
            FROM
                sensor_details fc
            WHERE
                fc.device = '{data.get('id')}'
            )
            SELECT
                sd.sensor_group,sd.sensor_id
            FROM
                sensor_details sd
            INNER JOIN
                LatestSensor ls ON ls.id = sd.id AND ls.row_num = 1
            """
        elif q == SQLQuery.ADD_FACT_GROUP_DEVICE:
            print(data['group'])
            group_value = data.get('group') if data.get('group') is not None else 'NULL'
            wifi_value = data.get('wifi') if data.get('wifi') is not None else 1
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
        elif q == SQLQuery.ADD_NODE_SERVER:
            return f"""
            INSERT INTO node_server (id, server)
            values (
            '{data.get('id')}',
            '{data.get('server')}')
            """
        elif q == SQLQuery.UPDATE_NODE_SERVER:
            return f"""
            UPDATE node_server
            SET server = '{data.get('server')}'
            where id = '{data.get('id')}'
            """
        elif q == SQLQuery.GET_LAST_NODE_ID:
            return f"""
            SELECT * from node_server order by ts desc limit 1 
            """
