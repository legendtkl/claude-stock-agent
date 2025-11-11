#!/usr/bin/env python
"""
Stock Analysis Module for Claude Code Subagent
Provides real-time US stock market data analysis using yfinance
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import sys
import json
import time
import warnings
warnings.filterwarnings('ignore')

def get_realtime_data(ticker):
    """Fetch real-time stock data and extended financial metrics"""
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        data = {
            'symbol': ticker.upper(),
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'currentPrice': info.get('currentPrice') or info.get('regularMarketPrice', 0),
            'previousClose': info.get('previousClose') or info.get('regularMarketPreviousClose', 0),
            'open': info.get('open') or info.get('regularMarketOpen', 0),
            'dayHigh': info.get('dayHigh') or info.get('regularMarketDayHigh', 0),
            'dayLow': info.get('dayLow') or info.get('regularMarketDayLow', 0),
            'volume': info.get('volume') or info.get('regularMarketVolume', 0),
            'avgVolume': info.get('averageVolume', 0),
            'avgVolume10days': info.get('averageVolume10days', 0),
            'marketCap': info.get('marketCap', 0),
            'fiftyTwoWeekHigh': info.get('fiftyTwoWeekHigh', 0),
            'fiftyTwoWeekLow': info.get('fiftyTwoWeekLow', 0),
            # Valuation metrics
            'trailingPE': info.get('trailingPE', 0),
            'forwardPE': info.get('forwardPE', 0),
            'pegRatio': info.get('pegRatio', 0),
            'priceToSalesTrailing12Months': info.get('priceToSalesTrailing12Months', 0),
            'priceToBook': info.get('priceToBook', 0),
            'enterpriseValue': info.get('enterpriseValue', 0),
            'enterpriseToRevenue': info.get('enterpriseToRevenue', 0),
            'enterpriseToEbitda': info.get('enterpriseToEbitda', 0),
            # Profitability metrics
            'profitMargins': info.get('profitMargins', 0),
            'grossMargins': info.get('grossMargins', 0),
            'operatingMargins': info.get('operatingMargins', 0),
            'returnOnAssets': info.get('returnOnAssets', 0),
            'returnOnEquity': info.get('returnOnEquity', 0),
            # Growth metrics
            'revenueGrowth': info.get('revenueGrowth', 0),
            'earningsGrowth': info.get('earningsGrowth', 0),
            'earningsQuarterlyGrowth': info.get('earningsQuarterlyGrowth', 0),
            'revenueQuarterlyGrowth': info.get('revenueQuarterlyGrowth', 0),
            # Financial health
            'currentRatio': info.get('currentRatio', 0),
            'quickRatio': info.get('quickRatio', 0),
            'debtToEquity': info.get('debtToEquity', 0),
            'totalCash': info.get('totalCash', 0),
            'totalDebt': info.get('totalDebt', 0),
            'freeCashflow': info.get('freeCashflow', 0),
            'operatingCashflow': info.get('operatingCashflow', 0),
            # Dividend related
            'dividendYield': info.get('dividendYield', 0),
            'dividendRate': info.get('dividendRate', 0),
            'payoutRatio': info.get('payoutRatio', 0),
            'fiveYearAvgDividendYield': info.get('fiveYearAvgDividendYield', 0),
            # Other metrics
            'beta': info.get('beta', 0),
            'sharesOutstanding': info.get('sharesOutstanding', 0),
            'floatShares': info.get('floatShares', 0),
            'sharesShort': info.get('sharesShort', 0),
            'shortRatio': info.get('shortRatio', 0),
            'shortPercentOfFloat': info.get('shortPercentOfFloat', 0),
            'heldPercentInsiders': info.get('heldPercentInsiders', 0),
            'heldPercentInstitutions': info.get('heldPercentInstitutions', 0),
            # Analyst ratings
            'recommendationKey': info.get('recommendationKey', 'N/A'),
            'recommendationMean': info.get('recommendationMean', 0),
            'numberOfAnalystOpinions': info.get('numberOfAnalystOpinions', 0),
            'targetHighPrice': info.get('targetHighPrice', 0),
            'targetLowPrice': info.get('targetLowPrice', 0),
            'targetMeanPrice': info.get('targetMeanPrice', 0),
            'targetMedianPrice': info.get('targetMedianPrice', 0),
        }
        
        if data['currentPrice'] and data['previousClose']:
            data['change'] = data['currentPrice'] - data['previousClose']
            data['changePercent'] = (data['change'] / data['previousClose']) * 100
        else:
            data['change'] = 0
            data['changePercent'] = 0
            
        return data
    except Exception as e:
        print(f"Error: {str(e)}")
        return None

def calculate_technical_indicators(ticker, period='3mo'):
    """Calculate extended technical indicators"""
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period=period)
        
        if hist.empty:
            return None
        
        # Moving averages (multiple periods)
        hist['MA5'] = hist['Close'].rolling(window=5).mean()
        hist['MA10'] = hist['Close'].rolling(window=10).mean()
        hist['MA20'] = hist['Close'].rolling(window=20).mean()
        hist['MA50'] = hist['Close'].rolling(window=50).mean()
        hist['MA200'] = hist['Close'].rolling(window=200).mean() if len(hist) >= 200 else None
        
        # EMA (Exponential Moving Average)
        hist['EMA12'] = hist['Close'].ewm(span=12, adjust=False).mean()
        hist['EMA26'] = hist['Close'].ewm(span=26, adjust=False).mean()
        
        # RSI (14-day and 9-day)
        delta = hist['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
        rs = gain / loss
        hist['RSI14'] = 100 - (100 / (1 + rs))
        
        gain9 = (delta.where(delta > 0, 0)).rolling(window=9).mean()
        loss9 = (-delta.where(delta < 0, 0)).rolling(window=9).mean()
        rs9 = gain9 / loss9
        hist['RSI9'] = 100 - (100 / (1 + rs9))
        
        # MACD
        hist['MACD'] = hist['EMA12'] - hist['EMA26']
        hist['Signal'] = hist['MACD'].ewm(span=9, adjust=False).mean()
        hist['MACD_Histogram'] = hist['MACD'] - hist['Signal']
        
        # Bollinger Bands
        hist['BB_Middle'] = hist['Close'].rolling(window=20).mean()
        bb_std = hist['Close'].rolling(window=20).std()
        hist['BB_Upper'] = hist['BB_Middle'] + (bb_std * 2)
        hist['BB_Lower'] = hist['BB_Middle'] - (bb_std * 2)
        hist['BB_Width'] = hist['BB_Upper'] - hist['BB_Lower']
        hist['BB_PCT'] = (hist['Close'] - hist['BB_Lower']) / (hist['BB_Upper'] - hist['BB_Lower'])
        
        # Stochastic Oscillator
        low_14 = hist['Low'].rolling(window=14).min()
        high_14 = hist['High'].rolling(window=14).max()
        hist['%K'] = 100 * ((hist['Close'] - low_14) / (high_14 - low_14))
        hist['%D'] = hist['%K'].rolling(window=3).mean()
        
        # ATR (Average True Range)
        high_low = hist['High'] - hist['Low']
        high_close = np.abs(hist['High'] - hist['Close'].shift())
        low_close = np.abs(hist['Low'] - hist['Close'].shift())
        ranges = pd.concat([high_low, high_close, low_close], axis=1)
        true_range = np.max(ranges, axis=1)
        hist['ATR'] = true_range.rolling(14).mean()
        
        # Williams %R
        hist['Williams_%R'] = -100 * ((high_14 - hist['Close']) / (high_14 - low_14))
        
        # CCI (Commodity Channel Index)
        tp = (hist['High'] + hist['Low'] + hist['Close']) / 3
        hist['CCI'] = (tp - tp.rolling(20).mean()) / (0.015 * tp.rolling(20).std())
        
        # OBV (On-Balance Volume)
        obv = [0]
        for i in range(1, len(hist)):
            if hist['Close'].iloc[i] > hist['Close'].iloc[i-1]:
                obv.append(obv[-1] + hist['Volume'].iloc[i])
            elif hist['Close'].iloc[i] < hist['Close'].iloc[i-1]:
                obv.append(obv[-1] - hist['Volume'].iloc[i])
            else:
                obv.append(obv[-1])
        hist['OBV'] = obv
        
        # MFI (Money Flow Index)
        typical_price = (hist['High'] + hist['Low'] + hist['Close']) / 3
        money_flow = typical_price * hist['Volume']
        positive_flow = []
        negative_flow = []
        
        for i in range(1, len(typical_price)):
            if typical_price.iloc[i] > typical_price.iloc[i-1]:
                positive_flow.append(money_flow.iloc[i])
                negative_flow.append(0)
            elif typical_price.iloc[i] < typical_price.iloc[i-1]:
                negative_flow.append(money_flow.iloc[i])
                positive_flow.append(0)
            else:
                positive_flow.append(0)
                negative_flow.append(0)
        
        positive_mf = pd.Series(positive_flow).rolling(14).sum()
        negative_mf = pd.Series(negative_flow).rolling(14).sum()
        mfi = 100 * (positive_mf / (positive_mf + negative_mf))
        hist['MFI'] = pd.concat([pd.Series([np.nan]), mfi]).reset_index(drop=True)
        
        # VWAP (Volume Weighted Average Price)
        hist['VWAP'] = (hist['Volume'] * (hist['High'] + hist['Low'] + hist['Close']) / 3).cumsum() / hist['Volume'].cumsum()
        
        # Pivot Points
        hist['Pivot'] = (hist['High'] + hist['Low'] + hist['Close']) / 3
        hist['R1'] = 2 * hist['Pivot'] - hist['Low']
        hist['S1'] = 2 * hist['Pivot'] - hist['High']
        hist['R2'] = hist['Pivot'] + (hist['High'] - hist['Low'])
        hist['S2'] = hist['Pivot'] - (hist['High'] - hist['Low'])
        
        latest = hist.iloc[-1]
        prev = hist.iloc[-2] if len(hist) > 1 else None
        
        indicators = {
            # Moving averages
            'MA5': round(latest['MA5'], 2) if pd.notna(latest['MA5']) else 'N/A',
            'MA10': round(latest['MA10'], 2) if pd.notna(latest['MA10']) else 'N/A',
            'MA20': round(latest['MA20'], 2) if pd.notna(latest['MA20']) else 'N/A',
            'MA50': round(latest['MA50'], 2) if pd.notna(latest['MA50']) else 'N/A',
            'MA200': round(latest['MA200'], 2) if latest['MA200'] is not None and pd.notna(latest['MA200']) else 'N/A',
            'EMA12': round(latest['EMA12'], 2) if pd.notna(latest['EMA12']) else 'N/A',
            'EMA26': round(latest['EMA26'], 2) if pd.notna(latest['EMA26']) else 'N/A',
            # Oscillators
            'RSI14': round(latest['RSI14'], 2) if pd.notna(latest['RSI14']) else 'N/A',
            'RSI9': round(latest['RSI9'], 2) if pd.notna(latest['RSI9']) else 'N/A',
            'Stoch_%K': round(latest['%K'], 2) if pd.notna(latest['%K']) else 'N/A',
            'Stoch_%D': round(latest['%D'], 2) if pd.notna(latest['%D']) else 'N/A',
            'Williams_%R': round(latest['Williams_%R'], 2) if pd.notna(latest['Williams_%R']) else 'N/A',
            'CCI': round(latest['CCI'], 2) if pd.notna(latest['CCI']) else 'N/A',
            'MFI': round(latest['MFI'], 2) if pd.notna(latest['MFI']) else 'N/A',
            # Trend indicators
            'MACD': round(latest['MACD'], 3) if pd.notna(latest['MACD']) else 'N/A',
            'Signal': round(latest['Signal'], 3) if pd.notna(latest['Signal']) else 'N/A',
            'MACD_Histogram': round(latest['MACD_Histogram'], 3) if pd.notna(latest['MACD_Histogram']) else 'N/A',
            # Volatility indicators
            'BB_Upper': round(latest['BB_Upper'], 2) if pd.notna(latest['BB_Upper']) else 'N/A',
            'BB_Lower': round(latest['BB_Lower'], 2) if pd.notna(latest['BB_Lower']) else 'N/A',
            'BB_Width': round(latest['BB_Width'], 2) if pd.notna(latest['BB_Width']) else 'N/A',
            'BB_PCT': round(latest['BB_PCT'] * 100, 2) if pd.notna(latest['BB_PCT']) else 'N/A',
            'ATR': round(latest['ATR'], 2) if pd.notna(latest['ATR']) else 'N/A',
            # Volume indicators
            'OBV': round(latest['OBV'], 0) if pd.notna(latest['OBV']) else 'N/A',
            'OBV_Change': round(latest['OBV'] - prev['OBV'], 0) if prev is not None and pd.notna(latest['OBV']) and pd.notna(prev['OBV']) else 'N/A',
            # Others
            'VWAP': round(latest['VWAP'], 2) if pd.notna(latest['VWAP']) else 'N/A',
            'Pivot': round(latest['Pivot'], 2) if pd.notna(latest['Pivot']) else 'N/A',
            'R1': round(latest['R1'], 2) if pd.notna(latest['R1']) else 'N/A',
            'S1': round(latest['S1'], 2) if pd.notna(latest['S1']) else 'N/A',
            'R2': round(latest['R2'], 2) if pd.notna(latest['R2']) else 'N/A',
            'S2': round(latest['S2'], 2) if pd.notna(latest['S2']) else 'N/A',
        }
        
        return indicators
    except Exception as e:
        print(f"Indicator calculation error: {str(e)}")
        return None

def get_options_data(ticker):
    """Fetch options data (raw data only)"""
    try:
        stock = yf.Ticker(ticker)
        options_data = {
            'expiration_dates': [],
            'put_call_volumes': {}
        }
        
        options = stock.options
        if options:
            options_data['expiration_dates'] = list(options)
            
            # Get nearest expiry options data
            if len(options) > 0:
                exp_date = options[0]
                opt_chain = stock.option_chain(exp_date)
                
                calls_volume = opt_chain.calls['volume'].sum()
                puts_volume = opt_chain.puts['volume'].sum()
                calls_oi = opt_chain.calls['openInterest'].sum()
                puts_oi = opt_chain.puts['openInterest'].sum()
                
                options_data['nearest_expiry'] = exp_date
                options_data['put_call_volumes'] = {
                    'calls_volume': int(calls_volume) if pd.notna(calls_volume) else 0,
                    'puts_volume': int(puts_volume) if pd.notna(puts_volume) else 0,
                    'calls_open_interest': int(calls_oi) if pd.notna(calls_oi) else 0,
                    'puts_open_interest': int(puts_oi) if pd.notna(puts_oi) else 0,
                    'put_call_ratio': round(puts_volume / calls_volume, 2) if calls_volume > 0 else None
                }
        
        return options_data
    except Exception as e:
        return {'error': str(e)}

def fetch_stock_data(ticker, peer_tickers=None):
    """
    Fetch raw stock data, return JSON for AI analysis
    
    Args:
        ticker: Main stock ticker
        peer_tickers: List of peer stock tickers (optional)
    
    Returns:
        Dictionary containing all raw data, no analysis or judgments
    """
    result = {
        'ticker': ticker.upper(),
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'realtime_data': None,
        'technical_indicators': None,
        'options_data': None,
        'peer_data': None,
        'errors': []
    }
    
    # 1. Fetch real-time data and financial metrics
    try:
        result['realtime_data'] = get_realtime_data(ticker)
    except Exception as e:
        result['errors'].append(f"Real-time data fetch failed: {str(e)}")
    
    # 2. Fetch technical indicators (raw values)
    try:
        indicators = calculate_technical_indicators(ticker)
        if indicators:
            result['technical_indicators'] = indicators
    except Exception as e:
        result['errors'].append(f"Technical indicators fetch failed: {str(e)}")
    
    # 3. Fetch options data (raw data)
    try:
        result['options_data'] = get_options_data(ticker)
    except Exception as e:
        result['errors'].append(f"Options data fetch failed: {str(e)}")
    
    # 4. Fetch peer raw data (if peer list provided)
    if peer_tickers:
        try:
            peer_data = []
            # Dynamically adjust based on peer count, max 6
            max_peers = min(len(peer_tickers), 6)
            
            for i, peer in enumerate(peer_tickers[:max_peers]):
                # Add delay to avoid rate limiting
                if i > 0:
                    delay = 0.3 if max_peers <= 3 else 0.5
                    time.sleep(delay)
                
                try:
                    peer_stock = yf.Ticker(peer)
                    peer_info = peer_stock.info
                    
                    # Get comprehensive fundamental metrics
                    peer_data.append({
                        'ticker': peer,
                        'companyName': peer_info.get('longName', peer),
                        'price': peer_info.get('currentPrice', 0),
                        'marketCap': peer_info.get('marketCap', 0),
                        # Valuation metrics
                        'trailingPE': peer_info.get('trailingPE', 0),
                        'forwardPE': peer_info.get('forwardPE', 0),
                        'pegRatio': peer_info.get('pegRatio', 0),
                        'priceToSales': peer_info.get('priceToSalesTrailing12Months', 0),
                        'priceToBook': peer_info.get('priceToBook', 0),
                        'enterpriseValue': peer_info.get('enterpriseValue', 0),
                        'evToRevenue': peer_info.get('enterpriseToRevenue', 0),
                        'evToEbitda': peer_info.get('enterpriseToEbitda', 0),
                        # Profitability
                        'grossMargins': peer_info.get('grossMargins', 0),
                        'operatingMargins': peer_info.get('operatingMargins', 0),
                        'profitMargins': peer_info.get('profitMargins', 0),
                        'returnOnEquity': peer_info.get('returnOnEquity', 0),
                        'returnOnAssets': peer_info.get('returnOnAssets', 0),
                        # Growth
                        'revenueGrowth': peer_info.get('revenueGrowth', 0),
                        'earningsGrowth': peer_info.get('earningsGrowth', 0),
                        'revenueQuarterlyGrowth': peer_info.get('revenueQuarterlyGrowth', 0),
                        'earningsQuarterlyGrowth': peer_info.get('earningsQuarterlyGrowth', 0),
                        # Financial health
                        'currentRatio': peer_info.get('currentRatio', 0),
                        'debtToEquity': peer_info.get('debtToEquity', 0),
                        'freeCashflow': peer_info.get('freeCashflow', 0),
                        # Dividends
                        'dividendYield': peer_info.get('dividendYield', 0),
                        'payoutRatio': peer_info.get('payoutRatio', 0),
                        # Others
                        'beta': peer_info.get('beta', 0),
                        'recommendationKey': peer_info.get('recommendationKey', 'N/A'),
                    })
                except Exception as e:
                    result['errors'].append(f"Failed to fetch {peer} data: {str(e)}")
                    continue
                    
            result['peer_data'] = peer_data
        except Exception as e:
            result['errors'].append(f"Peer data fetch failed: {str(e)}")
    
    return result

def quick_price(ticker):
    """Quick price check for simple queries"""
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        
        price = info.get('currentPrice') or info.get('regularMarketPrice', 0)
        prev = info.get('previousClose', 0)
        change = price - prev if price and prev else 0
        change_pct = (change / prev * 100) if prev else 0
        
        return {
            'ticker': ticker.upper(),
            'price': price,
            'change': change,
            'change_pct': change_pct,
            'timestamp': datetime.now().strftime('%H:%M:%S')
        }
    except Exception as e:
        return {'error': str(e)}

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Stock Analysis Tool')
    parser.add_argument('ticker', help='Stock ticker symbol')
    parser.add_argument('--peers', help='Comma-separated list of peer tickers')
    parser.add_argument('--quick', action='store_true', help='Quick price check only')
    
    args = parser.parse_args()
    
    if args.quick:
        # Quick price check
        result = quick_price(args.ticker)
        if 'error' in result:
            print(f"Error: {result['error']}")
        else:
            print(f"{result['ticker']}: ${result['price']:.2f} ({result['change_pct']:+.2f}%)")
            print(f"Updated: {result['timestamp']}")
    else:
        # Full analysis
        peer_tickers = args.peers.split(',') if args.peers else None
        data = fetch_stock_data(args.ticker, peer_tickers)
        print(json.dumps(data, indent=2, ensure_ascii=False, default=str))