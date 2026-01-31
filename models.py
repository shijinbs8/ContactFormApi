
from sqlalchemy import Column,String,Integer


from database import Base

class Contact(Base):
    __tablename__= 'contacts'

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String)
    email=Column(String)
    message=Column(String)
