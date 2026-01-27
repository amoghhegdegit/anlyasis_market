class FundamentalAnalysis:
    @staticmethod
    def analyze(info_dict):
        """
        Analyze fundamental data dictionary from yfinance.
        """
        if not info_dict:
            return {"Status": "No Data"}

        metrics = {
            "PE_Ratio": info_dict.get('trailingPE'),
            "Forward_PE": info_dict.get('forwardPE'),
            "PEG_Ratio": info_dict.get('pegRatio'),
            "Price_to_Book": info_dict.get('priceToBook'),
            "Profit_Margin": info_dict.get('profitMargins'),
            "Revenue_Growth": info_dict.get('revenueGrowth'),
            "Debt_to_Equity": info_dict.get('debtToEquity'),
            "Sector": info_dict.get('sector'),
            "Industry": info_dict.get('industry')
        }
        
        # Simple Evaluation
        strengths = []
        weaknesses = []
        
        if metrics['PEG_Ratio'] and metrics['PEG_Ratio'] < 1:
            strengths.append("Undervalued based on PEG (< 1)")
        elif metrics['PEG_Ratio'] and metrics['PEG_Ratio'] > 2:
            weaknesses.append("Overvalued based on PEG (> 2)")
            
        if metrics['Profit_Margin'] and metrics['Profit_Margin'] > 0.2:
            strengths.append("High Profit Margin (> 20%)")
            
        metrics['Strengths'] = strengths
        metrics['Weaknesses'] = weaknesses
        
        return metrics
