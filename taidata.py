import requests
import pandas as pd
import os

print("Đang kết nối với vệ tinh NASA POWER lấy dữ liệu 5 năm...")

# Tọa độ Thái Nguyên và thời gian (2021 - 2025)
lat, lon = 21.59, 105.84
start_date = "20210101"
end_date = "20251231"

# Gọi API của NASA 
url = f"https://power.larc.nasa.gov/api/temporal/daily/point?parameters=PRECTOTCORR&community=AG&longitude={lon}&latitude={lat}&start={start_date}&end={end_date}&format=JSON"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    
    # Dữ liệu NASA trả về nằm trong dạng Dictionary: {"YYYYMMDD": luong_mua, ...}
    rain_data = data['properties']['parameter']['PRECTOTCORR']
    
    # Chuyển thành bảng Pandas
    df = pd.DataFrame(list(rain_data.items()), columns=['date_str', 'rainfall_mm'])
    
    # Xử lý Logic thời gian
    df['date'] = pd.to_datetime(df['date_str'], format='%Y%m%d')
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['day'] = df['date'].dt.day
    df['station'] = 'Thai_Nguyen'
    
    # Làm sạch
    df.loc[df['rainfall_mm'] < 0, 'rainfall_mm'] = 0.0
    
    # Sắp xếp lại thứ tự cột
    df = df[['date', 'year', 'month', 'day', 'rainfall_mm', 'station']]
    
    # Lưu vào file
    os.makedirs('data', exist_ok=True)
    file_path = 'data/rainfall_thai_nguyen_5years.csv'
    df.to_csv(file_path, index=False)
    
    print(f"Đã tải thành công {len(df)} ngày dữ liệu lượng mưa thực tế từ NASA.")
    print(f"Dữ liệu nằm ở: {file_path}")
    print("\nXem trước 5 ngày đầu tiên:")
    print(df.head())
else:
    print(f"Lỗi kết nối NASA API: Mã lỗi {response.status_code}")