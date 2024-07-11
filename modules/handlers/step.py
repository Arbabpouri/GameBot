from pydantic import BaseModel
from enum import unique, IntEnum


class BasePermission(BaseModel):
    PART: int


class GetBannerPermission(BasePermission):
    BANNER_TYPE_ID: int


@unique
class Step(IntEnum):
    ADD_NEW_CHANNEL = 0
    


step_limit = dict()


