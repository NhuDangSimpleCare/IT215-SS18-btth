from database import Base
from sqlalchemy import Column , Integer , String , ForeignKey
from sqlalchemy.orm import relationship

class DeparmentModel(Base): 
    __tablename__ = "derparment"
    id  = Column(Integer,primary_key=True)
    name  = Column(String(50),nullable=False)

    students = relationship("StudentModel",back_populates="department")
