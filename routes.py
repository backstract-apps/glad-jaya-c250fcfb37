from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/customers/id/')
async def get_customers_id(query: schemas.GetCustomersIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.get_customers_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/customers/id/')
async def put_customers_id(raw_data: schemas.PutCustomersId, db: Session = Depends(get_db)):
    try:
        return await service.put_customers_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/incidents/')
async def post_incidents(raw_data: schemas.PostIncidents, db: Session = Depends(get_db)):
    try:
        return await service.post_incidents(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/incidents/id/')
async def delete_incidents_id(query: schemas.DeleteIncidentsIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.delete_incidents_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/id/')
async def get_users_id(query: schemas.GetUsersIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(query: schemas.DeleteUsersIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/customers/')
async def get_customers(db: Session = Depends(get_db)):
    try:
        return await service.get_customers(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/customers/')
async def post_customers(raw_data: schemas.PostCustomers, db: Session = Depends(get_db)):
    try:
        return await service.post_customers(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/customers/id/')
async def delete_customers_id(query: schemas.DeleteCustomersIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.delete_customers_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/incident_updates/id/')
async def get_incident_updates_id(query: schemas.GetIncidentUpdatesIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.get_incident_updates_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/incident_updates/')
async def post_incident_updates(raw_data: schemas.PostIncidentUpdates, db: Session = Depends(get_db)):
    try:
        return await service.post_incident_updates(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/incident_updates/id/')
async def put_incident_updates_id(raw_data: schemas.PutIncidentUpdatesId, db: Session = Depends(get_db)):
    try:
        return await service.put_incident_updates_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/incident_updates/id/')
async def delete_incident_updates_id(query: schemas.DeleteIncidentUpdatesIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.delete_incident_updates_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/incidents/')
async def get_incidents(db: Session = Depends(get_db)):
    try:
        return await service.get_incidents(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/incidents/id/')
async def get_incidents_id(query: schemas.GetIncidentsIdQueryParams = Depends(), db: Session = Depends(get_db)):
    try:
        return await service.get_incidents_id(db, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/incidents/id/')
async def put_incidents_id(raw_data: schemas.PutIncidentsId, db: Session = Depends(get_db)):
    try:
        return await service.put_incidents_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/incident_updates/')
async def get_incident_updates(db: Session = Depends(get_db)):
    try:
        return await service.get_incident_updates(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

