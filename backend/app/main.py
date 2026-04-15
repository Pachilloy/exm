from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from . import crud, models, schemas
from .database import Base, SessionLocal, engine, get_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        if not crud.get_vehicles(db):
            crud.create_vehicle(
                db,
                schemas.VehicleCreate(
                    brand='MAN',
                    model='TGX',
                    plate_number='А123ВС77',
                    capacity_tons=20,
                    status='available',
                ),
            )
            crud.create_vehicle(
                db,
                schemas.VehicleCreate(
                    brand='Volvo',
                    model='FH16',
                    plate_number='В456ОР77',
                    capacity_tons=18,
                    status='in_service',
                ),
            )
        if not crud.get_orders(db):
            crud.create_order(
                db,
                schemas.OrderCreate(
                    cargo_name='Строительные материалы',
                    weight_tons=12.5,
                    departure_point='Москва',
                    destination_point='Тула',
                    delivery_date='2026-04-20',
                    status='new',
                    vehicle_id=1,
                ),
            )
    finally:
        db.close()

    yield


app = FastAPI(title='Cargo Transport API', lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)


@app.get('/')
def root():
    return {'message': 'Cargo Transport API is running'}


@app.get('/vehicles', response_model=list[schemas.VehicleRead])
def read_vehicles(db: Session = Depends(get_db)):
    return crud.get_vehicles(db)


@app.get('/vehicles/{vehicle_id}', response_model=schemas.VehicleRead)
def read_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    vehicle = crud.get_vehicle(db, vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail='Транспорт не найден')
    return vehicle


@app.post('/vehicles', response_model=schemas.VehicleRead, status_code=status.HTTP_201_CREATED)
def create_vehicle(vehicle: schemas.VehicleCreate, db: Session = Depends(get_db)):
    return crud.create_vehicle(db, vehicle)


@app.put('/vehicles/{vehicle_id}', response_model=schemas.VehicleRead)
def update_vehicle(vehicle_id: int, vehicle: schemas.VehicleUpdate, db: Session = Depends(get_db)):
    updated = crud.update_vehicle(db, vehicle_id, vehicle)
    if not updated:
        raise HTTPException(status_code=404, detail='Транспорт не найден')
    return updated


@app.delete('/vehicles/{vehicle_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_vehicle(db, vehicle_id)
    if not deleted:
        raise HTTPException(status_code=404, detail='Транспорт не найден')


@app.get('/orders', response_model=list[schemas.OrderRead])
def read_orders(db: Session = Depends(get_db)):
    return crud.get_orders(db)


@app.get('/orders/{order_id}', response_model=schemas.OrderRead)
def read_order(order_id: int, db: Session = Depends(get_db)):
    order = crud.get_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail='Заказ не найден')
    return order


@app.post('/orders', response_model=schemas.OrderRead, status_code=status.HTTP_201_CREATED)
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    if order.vehicle_id and not crud.get_vehicle(db, order.vehicle_id):
        raise HTTPException(status_code=400, detail='Указанный транспорт не существует')
    return crud.create_order(db, order)


@app.put('/orders/{order_id}', response_model=schemas.OrderRead)
def update_order(order_id: int, order: schemas.OrderUpdate, db: Session = Depends(get_db)):
    if order.vehicle_id and not crud.get_vehicle(db, order.vehicle_id):
        raise HTTPException(status_code=400, detail='Указанный транспорт не существует')
    updated = crud.update_order(db, order_id, order)
    if not updated:
        raise HTTPException(status_code=404, detail='Заказ не найден')
    return updated


@app.delete('/orders/{order_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_order(order_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_order(db, order_id)
    if not deleted:
        raise HTTPException(status_code=404, detail='Заказ не найден')
