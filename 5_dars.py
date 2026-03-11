import uvicorn
from fastapi import  FastAPI

app = FastAPI()

users =[
    {'id':1,'name':'Mirzohid','age':20,'location':'Namangan'},
    {'id':2,'name':'Jaloliddin','age':19,'location':'Kokand'},
    {'id':3,'name':'Ogabek','age':39,'location':'Fergana'},
    {'id':4,'name':'Ali','age':40, 'location':'Jizzax'},
    {'id':5,'name':'Vali','age':50,'location':'Samarqand'},
    {'id':6,'name':'Sobir','age':12,'location':'Andijon'},
]

@app.get('/')
def all_users():
    return users

@app.get('/users/')
def get_users() -> list[dict]:
    return users

@app.get('/users/{user_id}/')
def get_user(user_id:int):
    for user in users:
        if user.get('id') == user_id:
            return user

@app.get("/users/location/{user_location}/")
def get_location(user_location: str):
    for user in users:
        if user.get("location") == user_location:
            return user

if __name__ == "__main__":
    uvicorn.run(app,port=8001)