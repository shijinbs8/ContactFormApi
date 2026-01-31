import schemas 
import models
from sqlalchemy.orm import sessionmaker,Session
from database import engine,SessionLocal
models.Base.metadata.create_all(bind=engine)
from fastapi import FastAPI,Depends


app=FastAPI()

def get_db():
    """Dependency to get a database session for a single request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/contacts",response_model=schemas.ContactResponse,)
def create_contact(contact:schemas.ContactCreate,
                   db: Session = Depends(get_db)):
    new_contact=models.Contact(name=contact.name,email=contact.email,message=contact.message)
    db.add(new_contact)
    db.commit()
    db.refresh(new_contact)

    return new_contact
