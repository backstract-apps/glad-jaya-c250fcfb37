from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Customers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadCustomers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Incidents(BaseModel):
    customer_id: Optional[int]=None
    assigned_to_user_id: Optional[int]=None
    incident_type: Optional[str]=None
    status: Optional[str]=None
    description: Optional[str]=None
    parking_location_details: Optional[str]=None
    reported_at: Optional[Any]=None
    resolution_date: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadIncidents(BaseModel):
    customer_id: Optional[int]=None
    assigned_to_user_id: Optional[int]=None
    incident_type: Optional[str]=None
    status: Optional[str]=None
    description: Optional[str]=None
    parking_location_details: Optional[str]=None
    reported_at: Optional[Any]=None
    resolution_date: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class IncidentUpdates(BaseModel):
    incident_id: Optional[int]=None
    user_id: Optional[int]=None
    update_type: Optional[str]=None
    details: Optional[str]=None
    created_at: Optional[Any]=None


class ReadIncidentUpdates(BaseModel):
    incident_id: Optional[int]=None
    user_id: Optional[int]=None
    update_type: Optional[str]=None
    details: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutCustomersId(BaseModel):
    id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostIncidents(BaseModel):
    customer_id: Optional[int]=None
    assigned_to_user_id: Optional[int]=None
    incident_type: Optional[str]=None
    status: Optional[str]=None
    description: Optional[str]=None
    parking_location_details: Optional[str]=None
    reported_at: Optional[str]=None
    resolution_date: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCustomers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    phone_number: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostIncidentUpdates(BaseModel):
    incident_id: Optional[int]=None
    user_id: Optional[int]=None
    update_type: Optional[str]=None
    details: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutIncidentUpdatesId(BaseModel):
    id: Optional[int]=None
    incident_id: Optional[int]=None
    user_id: Optional[int]=None
    update_type: Optional[str]=None
    details: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutIncidentsId(BaseModel):
    id: Optional[int]=None
    customer_id: Optional[int]=None
    assigned_to_user_id: Optional[int]=None
    incident_type: Optional[str]=None
    status: Optional[str]=None
    description: Optional[str]=None
    parking_location_details: Optional[str]=None
    reported_at: Optional[str]=None
    resolution_date: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCustomersIdQueryParams(BaseModel):
    """Query parameter validation for get_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIncidentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_incidents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCustomersIdQueryParams(BaseModel):
    """Query parameter validation for delete_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIncidentUpdatesIdQueryParams(BaseModel):
    """Query parameter validation for get_incident_updates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIncidentUpdatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_incident_updates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIncidentsIdQueryParams(BaseModel):
    """Query parameter validation for get_incidents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
