from sqlalchemy import Column, Integer, String, Boolean, Date
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from db.database import Base

class User(Base):
    __tablename__ = "Users"
    
    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    username = Column(String(50), nullable=False)
    password = Column(String(50), nullable=False)
    status = Column(Boolean, default=True)
    created_at = Column(Date, server_default=func.current_date())
    
    # Relación con Tasks
    tasks = relationship("Task", back_populates="user")
    
    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}', status={self.status})>"