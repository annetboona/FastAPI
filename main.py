from fastapi import FastAPI
app = FastAPI()

from app.routes.issues import router as issues_router
from app.middleware.timer import timing_middleware

app.include_router(issues_router)

app.middleware("http")(timing_middleware)
#items =[
#  {"id":1, "name": "item one"},
#  {"id":1, "name": "item two"},
#  {"id":1, "name": "item three"},
#  {"id":1, "name": "item four"},
#
#]
#
#@app.get("/health")
#async def health_check():
#  return {"status": "ok"}


#@app.get("/items")
#def get_items():
#  return items
#
#@app.get("/items/{item_id}")
#def get_item(item_id: int):
#  for item in items:
#      if item["id"] == item_id:
#        return item
#  return {"error":"item not found"}
#
#@app.post("/items")
#def create_item(item:dict):
#  items.append(item)
#  return item