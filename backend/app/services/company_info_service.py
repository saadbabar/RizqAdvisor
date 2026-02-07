import yfinance as yf

class CompanyInfoService:

    PROHIBITED_SECTORS = [
          "Tobacco", "Wine", "Wineries", "Brewery", "Brewing",
          "Defense", "Gambling", "Weapons", "Alcohol", "Casinos",
          "Pork", "Adult Entertainment", "Conventional Finance"
      ]
    
    def __init__(self, ticker):
        self.ticker = ticker
        self.info = yf.Ticker(self.ticker).info

    def get_company_info(self):
        """Get all relevant company info"""
        return {
            'company_name': self.info.get('longName'),
            'industry': self.info.get('industry'),
            'sector': self.info.get('sector'),
            'country': self.info.get('country')
        }
    
    def haram_sector_check(self, sector: str, industry: str):
        for keyword in self.PROHIBITED_SECTORS:
            if keyword.lower() in sector.lower():
                return False
            
        for keyword in self.PROHIBITED_SECTORS:
            if keyword.lower() in industry.lower():
                return False
        return True