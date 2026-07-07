from fastapi import FastAPI, Request

from inventories_services import (
    SmartHomePlanCreate,
    create_plan,
    get_all_plans,
    get_plan
)

app = FastAPI()


@app.post("/smart-home-plans", status_code=201)
def add_plan(plan: SmartHomePlanCreate, request: Request):
    return create_plan(plan, request)


@app.get("/smart-home-plans")
def read_all_plans(request: Request):
    return get_all_plans(request)


@app.get("/smart-home-plans/{plan_id}")
def read_plan(plan_id: int, request: Request):
    return get_plan(plan_id, request)