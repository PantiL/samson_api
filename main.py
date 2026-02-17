from samson_api.samson import Samson

samson = Samson(api_key="28040d90b8715d7128099f02776367a1")
data = []
page = 1
next = True
while next:
    print(f"page - {page}")
    json = samson.sku(pagination_count=1000, pagination_page=page)
    data = data + json.get("data", [])
    meta = json.get("meta", {})
    pagination = meta.get("pagination", {})
    next = "next" in pagination
    page = page + 1
print(len(data))
