import pandas as pd
import numpy as np
INPUT_PATH  = r'D:\0306241229\customers_biendoidulieu_dataset.csv' 
OUTPUT_PATH = r'D:\0306241229\customers_biendoidulieu_dataset_cleaned.csv'
DATE_INPUT_FMT = '%d/%m/%Y'
DATE_OUTPUT_FMT = '%Y/%m/%d'     
SCORE_MAX = 10                     
ROLLING_WINDOW = 3              

try:
    print(f"Dang doc file tu: {INPUT_PATH} ...")
    df = pd.read_csv(INPUT_PATH)
    if 'order_date' in df.columns:
        df['order_date'] = pd.to_datetime(df['order_date'], format=DATE_INPUT_FMT, errors='coerce')
        df = df.sort_values(by='order_date')
        df['ngay_hien_thi'] = df['order_date'].dt.strftime(DATE_OUTPUT_FMT)
        print(f"-> Da dinh dang lai ngay thang theo mau: {DATE_OUTPUT_FMT}")
    if 'score' in df.columns:
        # Lấp đầy giá trị thiếu bằng 0
        df['score'] = df['score'].fillna(0)
        df['score'] = df['score'].clip(upper=SCORE_MAX)
    if 'income' in df.columns:
        df['income'] = pd.to_numeric(df['income'], errors='coerce').fillna(0)
    col_target = 'order_value' 
    if col_target in df.columns:
        col_new = f'{col_target}_smooth'
        df[col_new] = df[col_target].rolling(window=ROLLING_WINDOW).mean()
    #Điền trung vị
    df['age'] = df['age'].fillna(df['age'].median())
    df['order_value'] = df['order_value'].fillna(df['order_value'].median())
    df['height'] = df['height'].fillna(round(df['height'].median()))
    #Điền các ô có giá trị = 0  
    df['income'] = df['income'].replace(0, round(df['income'].median(),0))
    df['height'] = df['height'].replace(0, round(df['height'].median(),0))
    df['order_value'] = df['order_value'].replace(0, round(df['order_value'].median(),0))
    # Xuất ra file mới
    df.to_csv(OUTPUT_PATH, index=False, encoding='utf-8-sig') 
    # encoding='utf-8-sig' giúp mở bằng Excel không bị lỗi font tiếng Việt
    print(df.head())
except FileNotFoundError:
    print(f"LOI: Khong tim thay file tai duong dan: {INPUT_PATH}")
    print("Vui long kiem tra lai duong dan file.")
except Exception as e:
    print(f"LOI KHONG XAC DINH: {e}")