from pydantic import BaseModel, Field

class CompanyMetadata(BaseModel):
    company_name: str = Field(),
    industry: str = Field(),
    sector: str = Field(),
    country: str = Field()
    is_business_permissible: bool = Field()


class FinancialBreakdown(BaseModel):
    total_debt: float = Field(..., description="total debt in USD")
    market_cap: float = Field()
    debt_to_market_cap_ratio: bool = Field()
    interest_bearing_cash_by_market_cap: bool = Field()
    accounts_receivable_by_total_assets_ratio: bool = Field()
    is_compliant: bool = Field()

class ShariaComplianceModel(BaseModel):
    ticker: str = Field(..., description="Stock Ticker")
    company_metadata: CompanyMetadata
    financial_breakdown: FinancialBreakdown