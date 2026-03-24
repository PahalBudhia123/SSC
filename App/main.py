from fastapi import FastAPI
from App.routes import Shopping, suggestion,categorize_item,user_routes,purchasehistroy,today,prediction_routes
from App.database import engine,Base
from App.models import shopping_db
from App.models import auto_assign_category
from App.models import userdetails
from dotenv import load_dotenv
from App.routes import purchasehis
from fastapi.middleware.cors import CORSMiddleware


load_dotenv() 
app = FastAPI()
"""origins = [
    "http://localhost:5175",
    "http://127.0.0.1:5175",
    "http://127.0.0.1:62080",
    "http://127.0.0.1:8000/docs",
]"""


# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


#Base.metadata.create_all(bind = engine)

app.include_router(Shopping.router ,prefix="/shopping", tags = ["Shopping list"])
app.include_router(suggestion.router, prefix="/items",tags=["suggestions"])
app.include_router(categorize_item.router ,prefix="/category", tags=["category"])
app.include_router(user_routes.router,prefix="/user",tags=["Login/signin"])
app.include_router(purchasehis.router,prefix="/purchases",tags=["Purchanse History"] )
app.include_router(purchasehistroy.router,tags=["Predict"])
app.include_router(today.router,prefix="/shopping",tags=["Todayandhistory"])
app.include_router(prediction_routes.router,tags=["ml-prediction"])

@app.get("/")
def read_root():
    return  {"message": "Hello, AI Shopping List!"}