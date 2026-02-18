from samson_api.samson import Samson

samson = Samson(api_key="28040d90b8715d7128099f02776367a1")
data = []
page = 1
next = True
while next:
    print(f"page - {page}")
    json = samson.get_goods(pagination_count=10000, pagination_page=page)
    data = data + json.get("data", [])
    try:
        next = "next" in json["meta"]["pagination"]
        page = page + 1
    except KeyError:
        break
print(len(data))
