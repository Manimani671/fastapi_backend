from pydantic import BaseModel,ConfigDict


class Restaurant(BaseModel):
    id: int
    name: str
    cuisine: str
    location: str
    description: str
    rating: float
    average_cost: float
    image_url: str
    model_config = ConfigDict(from_attributes=True)

