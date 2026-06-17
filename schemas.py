from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class BusinessOrderItems(BaseModel):
    order_id: Optional[Union[int, float]]=None
    material_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadBusinessOrderItems(BaseModel):
    order_id: Optional[Union[int, float]]=None
    material_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class BusinessOrders(BaseModel):
    contact_id: Optional[Union[int, float]]=None
    order_type: str
    status: str
    order_date_dt: Optional[Any]=None
    expected_delivery_dt: Optional[Any]=None
    total_amount: Optional[float]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBusinessOrders(BaseModel):
    contact_id: Optional[Union[int, float]]=None
    order_type: str
    status: str
    order_date_dt: Optional[Any]=None
    expected_delivery_dt: Optional[Any]=None
    total_amount: Optional[float]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Contacts(BaseModel):
    contact_type: str
    name: str
    email: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    company_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadContacts(BaseModel):
    contact_type: str
    name: str
    email: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    company_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Materials(BaseModel):
    name: str
    category: Optional[str]=None
    unit: Optional[str]=None
    quantity_in_stock: Optional[Union[int, float]]=None
    unit_cost: Optional[float]=None
    reorder_level: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadMaterials(BaseModel):
    name: str
    category: Optional[str]=None
    unit: Optional[str]=None
    quantity_in_stock: Optional[Union[int, float]]=None
    unit_cost: Optional[float]=None
    reorder_level: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    payment_type: str
    amount: float
    payment_date_dt: Optional[Any]=None
    method: Optional[str]=None
    reference_order_id: Optional[Union[int, float]]=None
    reference_order_type: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadPayments(BaseModel):
    payment_type: str
    amount: float
    payment_date_dt: Optional[Any]=None
    method: Optional[str]=None
    reference_order_id: Optional[Union[int, float]]=None
    reference_order_type: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostMaterials(BaseModel):
    name: str = Field(..., max_length=255)
    category: Optional[str]=None
    unit: Optional[str]=None
    quantity_in_stock: Optional[Union[int, float]]=None
    unit_cost: Optional[Any]=None
    reorder_level: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMaterialsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=255)
    category: Optional[str]=None
    unit: Optional[str]=None
    quantity_in_stock: Optional[Union[int, float]]=None
    unit_cost: Optional[Any]=None
    reorder_level: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBusinessOrders(BaseModel):
    contact_id: Optional[Union[int, float]]=None
    order_type: str = Field(..., max_length=50)
    status: str = Field(..., max_length=50)
    order_date_dt: Optional[str]=None
    expected_delivery_dt: Optional[str]=None
    total_amount: Optional[Any]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBusinessOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    contact_id: Optional[Union[int, float]]=None
    order_type: str = Field(..., max_length=50)
    status: str = Field(..., max_length=50)
    order_date_dt: Optional[str]=None
    expected_delivery_dt: Optional[str]=None
    total_amount: Optional[Any]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    payment_type: str = Field(..., max_length=50)
    amount: Any = Field(...)
    payment_date_dt: Optional[str]=None
    method: Optional[str]=None
    reference_order_id: Optional[Union[int, float]]=None
    reference_order_type: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBusinessOrderItems(BaseModel):
    order_id: Optional[Union[int, float]]=None
    material_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: str = Field(..., max_length=100)
    payment_type: str = Field(..., max_length=50)
    amount: Any = Field(...)
    payment_date_dt: Optional[str]=None
    method: Optional[str]=None
    reference_order_id: Optional[Union[int, float]]=None
    reference_order_type: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostContacts(BaseModel):
    contact_type: str = Field(..., max_length=50)
    name: str = Field(..., max_length=255)
    email: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    company_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactsId(BaseModel):
    id: str = Field(..., max_length=100)
    contact_type: str = Field(..., max_length=50)
    name: str = Field(..., max_length=255)
    email: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    company_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBusinessOrderItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    order_id: Optional[Union[int, float]]=None
    material_id: Optional[Union[int, float]]=None
    quantity: Optional[Union[int, float]]=None
    unit_price: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMaterialsIdQueryParams(BaseModel):
    """Query parameter validation for get_materials_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMaterialsIdQueryParams(BaseModel):
    """Query parameter validation for delete_materials_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBusinessOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_business_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBusinessOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_business_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetContactsIdQueryParams(BaseModel):
    """Query parameter validation for get_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBusinessOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_business_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContactsIdQueryParams(BaseModel):
    """Query parameter validation for delete_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBusinessOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_business_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
