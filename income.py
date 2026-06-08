from fastapi import APIRouter

router = APIRouter()

@router.post("/income")
def add_income():
    return {"message": "Income added"}

@router.get("/income")
def get_income():
    return {"message": "List of income"}

@router.put("/income/{id}")
def update_income(id: int):
    return {"message": f"Income {id} updated"}

@router.delete("/income/{id}")
def delete_income(id: int):
    return {"message": f"Income {id} deleted"}