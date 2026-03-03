from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey
from src.database import Base

class RoomsOrm(Base):
    __tablename__ = 'rooms'
    
    id:Mapped[int] = mapped_column(primary_key=True)
    hotel_id:Mapped[int] = mapped_column(ForeignKey('hotels.id'))
    title:Mapped[str]
    description:Mapped[str | None]
    price:Mapped[int]
    quantity:Mapped[int]
    
    def __repr__(self):
        return f"Rooms(id={self.id}, hotel_id={self.hotel_id}, title={self.title}, description={self.description}, price={self.price}, quantity={self.quantity})"