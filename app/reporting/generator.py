from jinja2 import Template
import os

class ReportGenerator:
    def __init__(self, output_dir="reports"):
        self.output_dir = output_dir
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def generate_html_report(self, ticker, data, llm_analysis):
        """
        Generate an HTML report.
        """
        template_str = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Investment Report: {{ ticker }}</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; }
                h1, h2 { color: #2c3e50; }
                .container { max-width: 800px; margin: auto; }
                .metric { margin-bottom: 10px; }
                .box { border: 1px solid #ddd; padding: 20px; border-radius: 5px; margin-bottom: 20px; background: #f9f9f9; }
                .sentiment { font-weight: bold; }
                .positive { color: green; }
                .negative { color: red; }
                .neutral { color: gray; }
                pre { white-space: pre-wrap; font-family: inherit; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Investment Analysis Report: {{ ticker }}</h1>
                <p>Date: {{ date }}</p>
                
                <div class="box">
                    <h2>Market Data</h2>
                    <div class="metric"><strong>Current Price:</strong> ${{ data.current_price }}</div>
                    <div class="metric"><strong>Technical Signal:</strong> {{ data.tech_signal }}</div>
                    <div class="metric"><strong>RSI:</strong> {{ data.rsi }}</div>
                    <div class="metric"><strong>MACD:</strong> {{ data.macd }}</div>
                </div>

                <div class="box">
                    <h2>Fundamental Snapshot</h2>
                    <div class="metric"><strong>Sector:</strong> {{ data.fundamentals.get('Sector', 'N/A') }}</div>
                    <div class="metric"><strong>PE Ratio:</strong> {{ data.fundamentals.get('PE_Ratio', 'N/A') }}</div>
                    <div class="metric"><strong>PEG Ratio:</strong> {{ data.fundamentals.get('PEG_Ratio', 'N/A') }}</div>
                </div>

                <div class="box">
                    <h2>Sentiment Analysis</h2>
                    <div class="metric"><strong>Score:</strong> {{ data.sentiment.get('Score', 0) }}</div>
                    <div class="metric"><strong>Verdict:</strong> <span class="{{ data.sentiment.get('Sentiment', 'NEUTRAL').lower() }}">{{ data.sentiment.get('Sentiment', 'NEUTRAL') }}</span></div>
                    <div class="metric"><strong>Headlines:</strong>
                        <ul>
                        {% for h in data.sentiment.get('Sample_Headlines', []) %}
                            <li>{{ h }}</li>
                        {% endfor %}
                        </ul>
                    </div>
                </div>

                <div class="box">
                    <h2>AI Analyst Report</h2>
                    <pre>{{ llm_analysis }}</pre>
                </div>
                
                <div class="box">
                    <h2>Price Prediction (Next 30 Days Trend)</h2>
                    <p>Expected Trend: {{ data.prediction_trend }}</p>
                </div>

            </div>
        </body>
        </html>
        """
        
        from datetime import datetime
        template = Template(template_str)
        html_content = template.render(
            ticker=ticker,
            date=datetime.now().strftime("%Y-%m-%d"),
            data=data,
            llm_analysis=llm_analysis
        )
        
        filename = os.path.join(self.output_dir, f"{ticker}_report.html")
        with open(filename, "w", encoding='utf-8') as f:
            f.write(html_content)
            
        return filename
