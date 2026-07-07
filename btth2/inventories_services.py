from fastapi import Request, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.exc import SQLAlchemyError
from datetime import datetime
from database import SessionLocal
from models import SmartHomePlan
class SmartHomePlanCreate(BaseModel):
    plan_code: str = Field(..., min_length=1)
    plan_name: str = Field(..., min_length=1)
    device_quantity: int = Field(..., gt=0)
    price: float = Field(..., gt=0)


def response_format(statusCode, message, error, data, path):
    return {
        "statusCode": statusCode,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }
def create_plan(plan: SmartHomePlanCreate, request: Request):

    db = SessionLocal()

    try:

        exist = db.query(SmartHomePlan).filter(
            SmartHomePlan.plan_code == plan.plan_code
        ).first()

        if exist:
            return response_format(
                400,
                "Plan code already exists",
                "Bad Request",
                None,
                request.url.path
            )

        new_plan = SmartHomePlan(
            plan_code=plan.plan_code,
            plan_name=plan.plan_name,
            device_quantity=plan.device_quantity,
            price=plan.price
        )

        db.add(new_plan)
        db.commit()
        db.refresh(new_plan)

        return response_format(
            201,
            "Thêm gói thiết bị thành công",
            None,
            {
                "id": new_plan.id,
                "plan_code": new_plan.plan_code,
                "plan_name": new_plan.plan_name,
                "device_quantity": new_plan.device_quantity,
                "price": new_plan.price
            },
            request.url.path
        )

    except SQLAlchemyError:

        db.rollback()

        return response_format(
            500,
            "Database Error",
            "Internal Server Error",
            None,
            request.url.path
        )

    finally:
        db.close()
def get_all_plans(request: Request):

    db = SessionLocal()

    try:

        plans = db.query(SmartHomePlan).all()

        result = []

        for plan in plans:
            result.append(
                {
                    "id": plan.id,
                    "plan_code": plan.plan_code,
                    "plan_name": plan.plan_name,
                    "device_quantity": plan.device_quantity,
                    "price": plan.price
                }
            )

        return response_format(
            200,
            "Lấy danh sách thành công",
            None,
            result,
            request.url.path
        )

    except SQLAlchemyError:

        return response_format(
            500,
            "Database Error",
            "Internal Server Error",
            None,
            request.url.path
        )

    finally:
        db.close()

def get_plan(plan_id: int, request: Request):

    db = SessionLocal()

    try:

        plan = db.query(SmartHomePlan).filter(
            SmartHomePlan.id == plan_id
        ).first()

        if not plan:
            raise HTTPException(
                status_code=404,
                detail="Plan not found"
            )

        return response_format(
            200,
            "Lấy chi tiết thành công",
            None,
            {
                "id": plan.id,
                "plan_code": plan.plan_code,
                "plan_name": plan.plan_name,
                "device_quantity": plan.device_quantity,
                "price": plan.price
            },
            request.url.path
        )

    finally:
        db.close()