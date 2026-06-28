import requests
import pandas as pd
import json

def get_pcf_data_python(fund_code, date_str):
    # API URL
    url = "https://www.ezmoney.com.tw/ETF/Transaction/GetPCF"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Content-Type": "application/json; charset=UTF-8",
        "Referer": "https://www.ezmoney.com.tw/ETF/Transaction/PCF"
    }
    
    payload = {
        "fundCode": fund_code, 
        "date": date_str, 
        "specificDate": True
    }
    
    session = requests.Session()
    response = session.post(url, headers=headers, json=payload)
    
    if response.status_code == 200:
        return response.json()
    else:
        print(f"請求失敗，狀態碼: {response.status_code}")
        return None

def get_full_stock_holdings(fund_code, date_str):
    raw_json = get_pcf_data_python(fund_code, date_str)
    
    if not raw_json or 'asset' not in raw_json:
        print("未獲取到資產(asset)資料。")
        return pd.DataFrame()

    all_holdings = []
    
    # 所有的資產類別 (例如 ST: 股票, 或者其他期貨類別)
    for asset_item in raw_json['asset']:
        # 如果該資產類別包含 Details，就把它們全部加入列表
        if 'Details' in asset_item and isinstance(asset_item['Details'], list):
            all_holdings.extend(asset_item['Details'])
    
    if not all_holdings:
        print("沒有找到任何持股明細(Details)。")
        return pd.DataFrame()

    # 轉換為 DataFrame
    df = pd.DataFrame(all_holdings)
    
    # 清洗與重新命名欄位，統一對應到你需要的格式
    # 如果 API 變更，請檢查 raw_json 裡定義的 ColumnName
    mapping = {
        'DetailCode': 'stockCode',
        'DetailName': 'stockName',
        'Share': 'volumn'
    }
    
    # 只選取存在的欄位進行處理
    existing_cols = {k: v for k, v in mapping.items() if k in df.columns}
    df = df.rename(columns=existing_cols)
    
    return df

if __name__ == "__main__":
    fund_code = "49YTW"
    date_str = "115/06/26"
    
    df = get_full_stock_holdings(fund_code, date_str)
    
    if not df.empty:
        print(f"成功抓取！總筆數: {len(df)}")
        print(df.to_string())
        
        # 若要存成 Excel 或 CSV 方便檢查：
        #df.to_csv("all_holdings.csv", index=False, encoding='utf-8-sig')
    else:
        print("無法取得持股資料。")