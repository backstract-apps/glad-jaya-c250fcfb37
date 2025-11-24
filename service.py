from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_customers_id(db: Session, id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))

    customers_one = query.first()

    customers_one = (
        (
            customers_one.to_dict()
            if hasattr(customers_one, "to_dict")
            else vars(customers_one)
        )
        if customers_one
        else customers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_one": customers_one},
    }
    return res


async def put_customers_id(db: Session, raw_data: schemas.PutCustomersId):
    id: int = raw_data.id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))
    customers_edited_record = query.first()

    if customers_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "phone_number": phone_number,
        }.items():
            setattr(customers_edited_record, key, value)

        db.commit()
        db.refresh(customers_edited_record)

        customers_edited_record = (
            customers_edited_record.to_dict()
            if hasattr(customers_edited_record, "to_dict")
            else vars(customers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_edited_record": customers_edited_record},
    }
    return res


async def post_incidents(db: Session, raw_data: schemas.PostIncidents):
    customer_id: int = raw_data.customer_id
    assigned_to_user_id: int = raw_data.assigned_to_user_id
    incident_type: str = raw_data.incident_type
    status: str = raw_data.status
    description: str = raw_data.description
    parking_location_details: str = raw_data.parking_location_details
    reported_at: str = convert_to_datetime(raw_data.reported_at)
    resolution_date: str = convert_to_datetime(raw_data.resolution_date)
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "status": status,
        "created_at": created_at,
        "updated_at": updated_at,
        "customer_id": customer_id,
        "description": description,
        "reported_at": reported_at,
        "incident_type": incident_type,
        "resolution_date": resolution_date,
        "assigned_to_user_id": assigned_to_user_id,
        "parking_location_details": parking_location_details,
    }
    new_incidents = models.Incidents(**record_to_be_added)
    db.add(new_incidents)
    db.commit()
    db.refresh(new_incidents)
    incidents_inserted_record = new_incidents.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incidents_inserted_record": incidents_inserted_record},
    }
    return res


async def delete_incidents_id(db: Session, id: int):

    query = db.query(models.Incidents)
    query = query.filter(and_(models.Incidents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        incidents_deleted = record_to_delete.to_dict()
    else:
        incidents_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incidents_deleted": incidents_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "is_active": is_active,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "is_active": is_active,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_customers(db: Session):

    query = db.query(models.Customers)

    customers_all = query.all()
    customers_all = (
        [new_data.to_dict() for new_data in customers_all]
        if customers_all
        else customers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_all": customers_all},
    }
    return res


async def post_customers(db: Session, raw_data: schemas.PostCustomers):
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    phone_number: str = raw_data.phone_number
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "email": email,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "phone_number": phone_number,
    }
    new_customers = models.Customers(**record_to_be_added)
    db.add(new_customers)
    db.commit()
    db.refresh(new_customers)
    customers_inserted_record = new_customers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_inserted_record": customers_inserted_record},
    }
    return res


async def delete_customers_id(db: Session, id: int):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customers_deleted = record_to_delete.to_dict()
    else:
        customers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_deleted": customers_deleted},
    }
    return res


async def get_incident_updates_id(db: Session, id: int):

    query = db.query(models.IncidentUpdates)
    query = query.filter(and_(models.IncidentUpdates.id == id))

    incident_updates_one = query.first()

    incident_updates_one = (
        (
            incident_updates_one.to_dict()
            if hasattr(incident_updates_one, "to_dict")
            else vars(incident_updates_one)
        )
        if incident_updates_one
        else incident_updates_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incident_updates_one": incident_updates_one},
    }
    return res


async def post_incident_updates(db: Session, raw_data: schemas.PostIncidentUpdates):
    incident_id: int = raw_data.incident_id
    user_id: int = raw_data.user_id
    update_type: str = raw_data.update_type
    details: str = raw_data.details
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "details": details,
        "user_id": user_id,
        "created_at": created_at,
        "incident_id": incident_id,
        "update_type": update_type,
    }
    new_incident_updates = models.IncidentUpdates(**record_to_be_added)
    db.add(new_incident_updates)
    db.commit()
    db.refresh(new_incident_updates)
    incident_updates_inserted_record = new_incident_updates.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incident_updates_inserted_record": incident_updates_inserted_record},
    }
    return res


async def put_incident_updates_id(db: Session, raw_data: schemas.PutIncidentUpdatesId):
    id: int = raw_data.id
    incident_id: int = raw_data.incident_id
    user_id: int = raw_data.user_id
    update_type: str = raw_data.update_type
    details: str = raw_data.details
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.IncidentUpdates)
    query = query.filter(and_(models.IncidentUpdates.id == id))
    incident_updates_edited_record = query.first()

    if incident_updates_edited_record:
        for key, value in {
            "id": id,
            "details": details,
            "user_id": user_id,
            "created_at": created_at,
            "incident_id": incident_id,
            "update_type": update_type,
        }.items():
            setattr(incident_updates_edited_record, key, value)

        db.commit()
        db.refresh(incident_updates_edited_record)

        incident_updates_edited_record = (
            incident_updates_edited_record.to_dict()
            if hasattr(incident_updates_edited_record, "to_dict")
            else vars(incident_updates_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incident_updates_edited_record": incident_updates_edited_record},
    }
    return res


async def delete_incident_updates_id(db: Session, id: int):

    query = db.query(models.IncidentUpdates)
    query = query.filter(and_(models.IncidentUpdates.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        incident_updates_deleted = record_to_delete.to_dict()
    else:
        incident_updates_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incident_updates_deleted": incident_updates_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_incidents(db: Session):

    query = db.query(models.Incidents)

    incidents_all = query.all()
    incidents_all = (
        [new_data.to_dict() for new_data in incidents_all]
        if incidents_all
        else incidents_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incidents_all": incidents_all},
    }
    return res


async def get_incidents_id(db: Session, id: int):

    query = db.query(models.Incidents)
    query = query.filter(and_(models.Incidents.id == id))

    incidents_one = query.first()

    incidents_one = (
        (
            incidents_one.to_dict()
            if hasattr(incidents_one, "to_dict")
            else vars(incidents_one)
        )
        if incidents_one
        else incidents_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incidents_one": incidents_one},
    }
    return res


async def put_incidents_id(db: Session, raw_data: schemas.PutIncidentsId):
    id: int = raw_data.id
    customer_id: int = raw_data.customer_id
    assigned_to_user_id: int = raw_data.assigned_to_user_id
    incident_type: str = raw_data.incident_type
    status: str = raw_data.status
    description: str = raw_data.description
    parking_location_details: str = raw_data.parking_location_details
    reported_at: str = convert_to_datetime(raw_data.reported_at)
    resolution_date: str = convert_to_datetime(raw_data.resolution_date)
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Incidents)
    query = query.filter(and_(models.Incidents.id == id))
    incidents_edited_record = query.first()

    if incidents_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "created_at": created_at,
            "updated_at": updated_at,
            "customer_id": customer_id,
            "description": description,
            "reported_at": reported_at,
            "incident_type": incident_type,
            "resolution_date": resolution_date,
            "assigned_to_user_id": assigned_to_user_id,
            "parking_location_details": parking_location_details,
        }.items():
            setattr(incidents_edited_record, key, value)

        db.commit()
        db.refresh(incidents_edited_record)

        incidents_edited_record = (
            incidents_edited_record.to_dict()
            if hasattr(incidents_edited_record, "to_dict")
            else vars(incidents_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incidents_edited_record": incidents_edited_record},
    }
    return res


async def get_incident_updates(db: Session):

    query = db.query(models.IncidentUpdates)

    incident_updates_all = query.all()
    incident_updates_all = (
        [new_data.to_dict() for new_data in incident_updates_all]
        if incident_updates_all
        else incident_updates_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"incident_updates_all": incident_updates_all},
    }
    return res
