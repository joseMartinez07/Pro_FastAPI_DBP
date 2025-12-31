from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from db.database import Base

class Status(Base):
    __tablename__ = "Status"
    
    id_st = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    description = Column(String(100))
    
    def __repr__(self):
        return f"<Status(id_st={self.id_st}, description='{self.description}')>"