from database import Base
from sqlalchemy import Column , Integer , String , ForeignKey
from sqlalchemy.orm import relationship

class CourseModel(Base): 
    __tablename__ = "course"
    id  = Column(Integer,primary_key=True)
    name  = Column(String(50),nullable=False)
    status = Column(String(50),nullable=False)

    students = relationship("StudentModel",secondary="enrollment" ,back_populates="courses")