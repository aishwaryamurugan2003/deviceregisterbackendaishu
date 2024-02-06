from datetime import datetime



def form_generic_response(data: any):
    return {'data': data}


def format_nested_dict(rows,db_res):
    data = []
    for row in rows:
        columns = db_res.keys()
        json_object = {column: getattr(row, column) for column in columns}
        for key, value in json_object.items():
            if isinstance(value, datetime):
                    json_object[key] = value.strftime("%Y-%m-%d %H:%M:%S")
        data.append(json_object)
    return data