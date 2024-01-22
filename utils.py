
def form_generic_response(data: any):
    return {'data': data}


def format_nested_dict(p: dict):
    formatted = {}
    for k, v in p.items():
        split = k.split('.')
        if len(split) > 1:
            if formatted.get(split[0]) is None:
                formatted[split[0]] = {}
                formatted[split[0]][split[1]] = v
            else:
                formatted[split[0]][split[1]] = v
        else:
            formatted[split[0]] = v
    return formatted