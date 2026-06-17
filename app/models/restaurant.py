from sqlalchemy import Column, Integer, String, Float, DateTime
from app.core.database import Base


class Restaurant(Base):
    __tablename__ = "restarents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    cuisine = Column(String, nullable=False)
    location = Column(String, nullable=False)
    description = Column(String)
    rating = Column(Float)
    average_cost = Column(Float)
    image_url = Column(String, nullable=False)

