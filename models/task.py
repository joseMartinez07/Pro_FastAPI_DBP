from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from db.database import Base

class Task(Base):
    __tablename__ = "Tasks"
    
    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    user_id = Column(Integer, ForeignKey("Users.id"), nullable=False)
    title = Column(String(150), nullable=False)
    description = Column(String(255))
    status = Column(Integer, default=1)
    created_at = Column(Date, server_default=func.current_date())
    
    # Relaciones
    user = relationship("User", back_populates="tasks")
    
    def __repr__(self):
        return f"<Task(id={self.id}, title='{self.title}', status={self.status})>"