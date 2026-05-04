from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    type: Optional[str]=None


class ReadCategories(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    color: Optional[str]=None
    type: Optional[str]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    date_dt: Optional[Any]=None
    note: Optional[str]=None


class ReadTransactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[float]=None
    date_dt: Optional[Any]=None
    note: Optional[str]=None
    class Config:
        from_attributes = True


class Budgets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    month_dt: Optional[Any]=None
    limit_amount: Optional[float]=None


class ReadBudgets(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    month_dt: Optional[Any]=None
    limit_amount: Optional[float]=None
    class Config:
        from_attributes = True


class SavingsGoals(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    target_amount: Optional[float]=None
    saved_amount: Optional[float]=None
    target_date_dt: Optional[Any]=None


class ReadSavingsGoals(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    target_amount: Optional[float]=None
    saved_amount: Optional[float]=None
    target_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostBudgets(BaseModel):
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    month_dt: Optional[str]=None
    limit_amount: Optional[Any]=None

    class Config:
        from_attributes = True



class PutBudgetsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    category_id: Optional[int]=None
    month_dt: Optional[str]=None
    limit_amount: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    type: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    type: Optional[str]=None

    class Config:
        from_attributes = True



class PostSavingsGoals(BaseModel):
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    target_amount: Optional[Any]=None
    saved_amount: Optional[Any]=None
    target_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSavingsGoalsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    target_amount: Optional[Any]=None
    saved_amount: Optional[Any]=None
    target_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    date_dt: Optional[str]=None
    note: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    category_id: Optional[Union[int, float]]=None
    amount: Optional[Any]=None
    date_dt: Optional[str]=None
    note: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBudgetsIdQueryParams(BaseModel):
    """Query parameter validation for get_budgets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBudgetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_budgets_id"""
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


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSavingsGoalsIdQueryParams(BaseModel):
    """Query parameter validation for get_savings_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSavingsGoalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_savings_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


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
