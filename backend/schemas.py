from pydantic import BaseModel, Field
from typing import Literal

class CampaignInput(BaseModel):
    Age: int = Field(ge=0)
    Gender: str
    Income: float = Field(ge=0)
    CampaignChannel: str
    CampaignType: str
    AdSpend: float = Field(ge=0)
    ClickThroughRate: float = Field(ge=0, le=1)
    ConversionRate: float = Field(ge=0, le=1)
    WebsiteVisits: int = Field(ge=0)
    PagesPerVisit: float = Field(ge=0)
    TimeOnSite: float = Field(ge=0)
    SocialShares: int = Field(ge=0)
    EmailOpens: int = Field(ge=0)
    EmailClicks: int = Field(ge=0)
    PreviousPurchases: int = Field(ge=0)
    LoyaltyPoints: int = Field(ge=0)

class BatchCampaignInput(BaseModel):
    records: list[CampaignInput] = Field(
        min_length=1,
        max_length=10000
    )

class ChatMessage(BaseModel):

    role: Literal["user", "assistant"]

    content: str = Field(
        min_length=1,
        max_length=12000
    )


class ChatRequest(BaseModel):

    messages: list[ChatMessage] = Field(
        min_length=1,
        max_length=11
    )