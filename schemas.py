from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    goal: Optional[str]=None
    calorie_target: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    goal: Optional[str]=None
    calorie_target: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    title: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadRecipes(BaseModel):
    title: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    planned_date_dt: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    planned_date_dt: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class DailyLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[datetime.date]=None
    consumed_calories: Optional[Union[int, float]]=None
    water_ml: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadDailyLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[datetime.date]=None
    consumed_calories: Optional[Union[int, float]]=None
    water_ml: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Ingredients(BaseModel):
    recipe_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    amount: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadIngredients(BaseModel):
    recipe_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    amount: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    goal: Optional[str]=None
    calorie_target: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostDailyLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[Any]=None
    consumed_calories: Optional[Union[int, float]]=None
    water_ml: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    planned_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    title: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    planned_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostIngredients(BaseModel):
    recipe_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    amount: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDailyLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    log_date_dt: Optional[Any]=None
    consumed_calories: Optional[Union[int, float]]=None
    water_ml: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Union[int, float] = Field(...)
    title: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    goal: Optional[str]=None
    calorie_target: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIngredientsId(BaseModel):
    id: Union[int, float] = Field(...)
    recipe_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    amount: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIngredientsIdQueryParams(BaseModel):
    """Query parameter validation for get_ingredients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIngredientsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ingredients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
