from sqlalchemy import Column, Date, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from .database import Base


class Vehicle(Base):
    __tablename__ = 'vehicles'

    id = Column(Integer, primary_key=True, index=True)
    brand = Column(String(100), nullable=False)
    model = Column(String(100), nullable=False)
    plate_number = Column(String(20), nullable=False, unique=True, index=True)
    capacity_tons = Column(Float, nullable=False)
    status = Column(String(50), nullable=False, default='available')

    orders = relationship('Order', back_populates='vehicle', cascade='all,delete')


class Order(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True, index=True)
    cargo_name = Column(String(150), nullable=False)
    weight_tons = Column(Float, nullable=False)
    departure_point = Column(String(150), nullable=False)
    destination_point = Column(String(150), nullable=False)
    delivery_date = Column(Date, nullable=False)
    status = Column(String(50), nullable=False, default='new')
    vehicle_id = Column(Integer, ForeignKey('vehicles.id'), nullable=True)

    vehicle = relationship('Vehicle', back_populates='orders')
