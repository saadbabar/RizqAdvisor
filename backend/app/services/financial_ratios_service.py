import yfinance as yf
from app.schemas.aaoifi_compliance import (
    ShariaComplianceModel,
    FinancialBreakdown,
    CompanyMetadata
)
from app.services.company_info_service import CompanyInfoService

class FinancialRatios:
    def __init__(self, ticker):
        self.ticker = ticker
        self.info = yf.Ticker(self.ticker).info
        self.balance_sheet = yf.Ticker(self.ticker).balance_sheet
        # uninitialized
        self.totalDebt = None
        self.marketCap = None
        self.totalCash = None
        self.totalAssets = None
        self.accountsReceivable = None
        self.interest_bearing_investments = None
        self.debt_by_market_cap = None
        self.interest_bearing_cash_by_market_cap = None
        self.accounts_r_by_total_assets = None

    def get_balance_sheet(self):
        self.totalAssets = self.balance_sheet.loc['Total Assets'].iloc[0]

        if "Accounts Receivable" in self.balance_sheet.index.to_list():
            self.accountsReceivable = self.balance_sheet.loc["Accounts Receivable"].iloc[0]
        else:
            self.accountsReceivable = self.balance_sheet.loc["Receivables"].iloc[0]

        self.interest_bearing_investments = self.balance_sheet.loc["Cash Cash Equivalents And Short Term Investments"].iloc[0]

    def load_data(self):
        self.totalDebt = self.info['totalDebt']
        self.marketCap = self.info['marketCap']
        self.totalCash = self.info['totalCash']
        self.get_balance_sheet()

    # Debt to Market Cap Ratio
    # One of the AAOIFI intruments used to calculate sharia compliancy
    def debt_market_cap_ratio(self):
        # Divide debt by the market cap and ensure it is less than 33%
        ratio = self.totalDebt / self.marketCap

        # Set value for future reference
        self.debt_by_market_cap = ratio
        return True if ratio < 0.33 else False
    
    # Conservative estimate of interest bearing cash at hand
    def interest_bearing_cash_ratio(self):
        ratio = self.interest_bearing_investments / self.marketCap
        self.interest_bearing_cash_by_market_cap = ratio
        return True if ratio < 0.33 else False

    def accounts_receivable_by_total_assets_ratio(self):
        ratio = self.accountsReceivable / self.totalAssets

        self.accounts_r_by_total_assets = ratio
        return True if ratio < 0.49 else False 

    def is_compliant(self):
        if (self.debt_market_cap_ratio() and self.interest_bearing_cash_ratio() and self.accounts_receivable_by_total_assets_ratio()):
            return True
        else:
            return False
    
    def compliance_screen(self):
        self.load_data()

        financial_breakdown = FinancialBreakdown (
            total_debt=self.totalDebt,
            market_cap=self.marketCap,
            debt_to_market_cap_ratio= self.debt_market_cap_ratio(),
            interest_bearing_cash_by_market_cap=self.interest_bearing_cash_ratio(),
            accounts_receivable_by_total_assets_ratio=self.accounts_receivable_by_total_assets_ratio(),
            is_compliant=self.is_compliant()
        )

        company_info = CompanyInfoService(self.ticker)
        company_info_dict = company_info.get_company_info()

        company_meta_data = CompanyMetadata (
            company_name=company_info_dict['company_name'],
            industry=company_info_dict['industry'],
            sector=company_info_dict['sector'],
            country=company_info_dict["country"],
            is_business_permissible=company_info.haram_sector_check(company_info_dict['sector'], company_info_dict['industry'])
        )

        return ShariaComplianceModel (
            ticker=self.ticker,
            company_metadata=company_meta_data,
            financial_breakdown=financial_breakdown
        )



def main():
     ticker = 'T'
     print(f"\n{'='*70}")
     print(f"Testing Sharia Compliance Model for: {ticker}")
     print(f"{'='*70}\n")
    
     f = FinancialRatios(ticker)
     result = f.compliance_screen()
    
    # Print the populated model
     print("Model populated successfully!\n")
     print(result)
     print(f"\n{'='*70}")
     print("JSON Output:")
     print(f"{'='*70}\n")
     print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()