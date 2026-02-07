from fastapi import APIRouter, HTTPException
from app.schemas.aaoifi_compliance import ShariaComplianceModel
from app.services.financial_ratios_service import FinancialRatios

router = APIRouter(prefix="/api/v1/compliance/aaoifi", tags=["Sharia Compliance"])

@router.get("/{ticker}")
async def get_compliance(ticker: str):
    try:
        service = FinancialRatios(ticker)
        result = service.compliance_screen()
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))