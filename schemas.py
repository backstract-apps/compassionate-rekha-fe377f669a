from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Assets(BaseModel):
    coin_id: str
    symbol: str
    name: str
    logo_url: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAssets(BaseModel):
    coin_id: str
    symbol: str
    name: str
    logo_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Holdings(BaseModel):
    user_id: int
    asset_id: int
    total_quantity: float
    average_buy_price: float
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadHoldings(BaseModel):
    user_id: int
    asset_id: int
    total_quantity: float
    average_buy_price: float
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    holding_id: int
    transaction_type: str
    quantity: float
    price_per_unit: float
    total_amount: float
    transaction_date_dt: Any
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTransactions(BaseModel):
    holding_id: int
    transaction_type: str
    quantity: float
    price_per_unit: float
    total_amount: float
    transaction_date_dt: Any
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    display_name: Optional[str]=None
    preferred_currency: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    display_name: Optional[str]=None
    preferred_currency: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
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




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    holding_id: int = Field(...)
    transaction_type: str = Field(..., max_length=20)
    quantity: Any = Field(...)
    price_per_unit: Any = Field(...)
    total_amount: Any = Field(...)
    transaction_date_dt: str = Field(..., max_length=100)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: str = Field(..., max_length=100)
    holding_id: int = Field(...)
    transaction_type: str = Field(..., max_length=20)
    quantity: Any = Field(...)
    price_per_unit: Any = Field(...)
    total_amount: Any = Field(...)
    transaction_date_dt: str = Field(..., max_length=100)
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: int = Field(...)
    display_name: Optional[str]=None
    preferred_currency: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    display_name: Optional[str]=None
    preferred_currency: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostHoldings(BaseModel):
    user_id: int = Field(...)
    asset_id: int = Field(...)
    total_quantity: Any = Field(...)
    average_buy_price: Any = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutHoldingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    asset_id: int = Field(...)
    total_quantity: Any = Field(...)
    average_buy_price: Any = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAssets(BaseModel):
    coin_id: str = Field(..., max_length=50)
    symbol: str = Field(..., max_length=10)
    name: str = Field(..., max_length=100)
    logo_url: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAssetsId(BaseModel):
    id: str = Field(..., max_length=100)
    coin_id: str = Field(..., max_length=50)
    symbol: str = Field(..., max_length=10)
    name: str = Field(..., max_length=100)
    logo_url: Optional[str]=None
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



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetHoldingsIdQueryParams(BaseModel):
    """Query parameter validation for get_holdings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteHoldingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_holdings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAssetsIdQueryParams(BaseModel):
    """Query parameter validation for get_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAssetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_assets_id"""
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
