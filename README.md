# Link Video Demo 

- https://youtu.be/8t2xgHMqPrM

# Phân Tích Dữ Liệu Lượng Mưa Thái Nguyên (5 Năm)

## Nhóm 6:

- Lý Văn Cường
- Nguyễn Mạnh Hiếu
- Lý Văn Kiên
- Hầu Nhật Ninh
- Phạm Trung Hiếu
- Nguyễn Tuấn Anh (002)
- Nguyễn Phương Nam

---

## I. Cấu Trúc Thư Mục Dự Án

```
Rainfall_Analysis_Project/
│
├── notebooks/
│   ├── rainfall_analysis.ipynb        # Xử lý dữ liệu & phân tích bằng PySpark
│   └── visualizations.ipynb           # Trực quan hóa dữ liệu (Vẽ biểu đồ)
│
├── data/
│   └── rainfall_thai_nguyen_5years.csv # Dữ liệu gốc 
│
├── output/                            # Chứa 12 file CSV kết quả (Tự động sinh ra)
├── plots/                             # Chứa 7 file biểu đồ PNG (Tự động sinh ra)
│
├── .gitignore                         # File ẩn cấu hình Git
├── requirements.txt                   # Danh sách thư viện môi trường
├── taidata.py                         # Code để tải dữ liệu từ API vệ tinh NASA
└── README.md                          # Tài liệu dự án
```

---

## II. Giới Thiệu Dự Án

### Mục Tiêu
Phân tích dữ liệu lượng mưa tại Thái Nguyên trong giai đoạn 5 năm (2021-2025) bằng Apache PySpark. Dự án không chỉ hoàn thành 5 yêu cầu cơ bản mà còn áp dụng chiến thuật nâng cao để phát hiện các mô hình thời gian trong dữ liệu mưa.

### Phạm Vi Dữ Liệu
- Địa điểm: Thái Nguyên, Việt Nam
- Khoảng thời gian: 5 năm (2021-2025)
- Số lượng bản ghi: Ngày lượng mưa (mm)
- Định dạng: CSV

### Kết Quả Dự Kiến
- 12 file CSV chứa kết quả phân tích chi tiết
- 7 biểu đồ trực quan dữ liệu

---

## III. Công Nghệ Sử Dụng

### Môi Trường
- Java 17 (OpenJDK)
- Python 3.11
- Anaconda (môi trường: ds_spark)

### Thư Viện Chính
- Apache PySpark 3.5.0 (xử lý dữ liệu phân tán)
- Pandas (tiền xử lý dữ liệu)
- Matplotlib / Seaborn (trực quan hóa)
- NumPy (tính toán số học)

### Lý Do Chọn PySpark
Dữ liệu lượng mưa là dữ liệu chuỗi thời gian (time-series) yêu cầu xử lý tuần tự và nhóm hóa phức tạp. PySpark cung cấp các hàm Window Function để thực hiện chiến thuật "Islands & Gaps" một cách hiệu quả với độ phức tạp O(n).

---

## IV. Các Yêu Cầu Và Giải Pháp

### Yêu Cầu 1: Xác Định Năm Có Lượng Mưa Cao Nhất
Tính tổng lượng mưa (mm) cho từng năm, sắp xếp theo thứ tự giảm dần, lấy năm đứng đầu.

**Kết quả:** File `1_annual_rainfall.csv`

### Yêu Cầu 2: Trung Bình Lượng Mưa Các Năm (Sắp Xếp)
Tính trung bình lượng mưa hàng ngày cho mỗi năm, sắp xếp từ cao xuống thấp. Bổ sung: độ lệch chuẩn, giá trị min, max.

**Kết quả:** File `2_annual_average_sorted.csv`

### Yêu Cầu 3: Top 3 Tháng Cao Nhất (Năm Cao Kỷ Lục)
Lọc dữ liệu của năm có tổng mưa cao nhất (từ Yêu cầu 1), tìm 3 tháng có tổng lượng mưa lớn nhất.

**Kết quả:** File `3_top3_months_max_year.csv`

### Yêu Cầu 4: Trung Bình Lượng Mưa Theo Tháng (5 Năm)
Tính trung bình lượng mưa hàng ngày cho từng tháng (tập hợp tất cả 5 năm). Bổ sung: tổng, min, max, độ lệch chuẩn.

**Kết quả:** File `4_monthly_average.csv`

### Yêu Cầu 5: Phân Tích Nâng Cao
Bao gồm ba phần:
- Lượng mưa theo tháng-năm (ma trận)
- Các ngày mưa lớn (> 100mm)
- Xu hướng lượng mưa năm-sang-năm (percentage change)

**Kết quả:** Files `5a_monthly_by_year.csv`, `5b_heavy_rain_days.csv`, `5c_rainfall_trend.csv`

---

## V. Chiến Thuật Phân Tích Nâng Cao

### 1. Phát Hiện Đợt Mưa Liên Tục Dài Nhất

#### Mục tiêu
Tự động phát hiện tất cả các chuỗi ngày mưa liên tiếp mà không cần dò tìm thủ công.

#### Công Thức Cốt Lõi
```
Anchor_Date = Date - Row_Number(rainy_days)
```

Khi các ngày mưa liên tiếp trên lịch (consecutive), phép trừ này luôn cho cùng một giá trị Anchor_Date. Khi có gap, Anchor_Date thay đổi.

#### Quy Trình Thực Hiện

1. Lọc dữ liệu: Giữ chỉ các ngày có mưa (rainfall > 0)
2. Đánh số: Thêm cột Row_Number theo ngày
3. Tính Anchor: Công thức Anchor_Date = Date - Row_Number
4. Gom nhóm: Group By Anchor_Date để tìm các chuỗi liên tiếp
5. Thống kê: Đếm số ngày, tính tổng/trung bình lượng mưa

**Kết quả:** File `6_rainy_periods_islands_gaps.csv` (Top 20 đợt mưa)

**Ưu điểm:** Hiệu năng O(n), không cần vòng lặp phức tạp, có thể scale lên dữ liệu lớn.

### 2. Phát Hiện Hạn Hán Dài Nhất

#### Nguyên Lý
Áp dụng cùng chiến thuật với phát hiện đợt mưa liên tục, nhưng với các ngày không mưa (rainfall = 0).

#### Công Thức
```
Anchor_Date = Date - Row_Number(dry_days)
```

#### Kết Quả
File `7_drought_periods.csv` (Top 10 đợt hạn hán dài nhất)

#### Ứng Dụng Thực Tiễn
- Cảnh báo nguy hiểm hạn hán cho nông nghiệp
- Hỗ trợ quản lý nguồn nước
- Dự báo tác động môi trường

### 3. Phân Tích Cường Độ Mưa

#### Định Nghĩa Cường Độ
```
Intensity (mm/day) = Total_Rainfall / Number_of_Days
```

#### Phân Loại
1. Rất nhẹ: < 5 mm/ngày
2. Nhẹ: 5-20 mm/ngày
3. Trung bình: 20-50 mm/ngày
4. Mạnh: 50-100 mm/ngày
5. Cực mạnh: > 100 mm/ngày

#### Phân Tích Phục Hồi Sau Hạn
Khi hạn hán kết thúc (ngày tạnh mưa thay đổi thành ngày mưa), đo lường:
- Mạnh độ mưa lúc đầu tiên (recovery strength)
- So sánh với độ dài hạn hán trước đó
- Đánh giá liệu cây trồng có phục hồi hay không

#### Phân Loại Lực Phục Hồi
1. Yếu: < 10 mm (cây vẫn khó khăn)
2. Trung bình: 10-30 mm (phục hồi bình thường)
3. Mạnh: 30-60 mm (phục hồi tốt)
4. Rất mạnh: > 60 mm (phục hồi rất tốt)

#### Kết Quả
Files: `8a_monthly_intensity.csv`, `8b_intensity_categories.csv`, `8c_recovery_events.csv`

#### Ứng Dụng Thực Tiễn
- Dự báo lũ lụt (mạnh độ cao = nguy hiểm lũ)
- Cảnh báo sạt lở đất
- Quản lý hệ thống thoát nước

---

## VI. Kết Quả Output

### File CSV (12 Files)
Tất cả file CSV được lưu trong thư mục `output/`:

1. `1_annual_rainfall.csv` - Lượng mưa năm
2. `2_annual_average_sorted.csv` - Trung bình năm
3. `3_top3_months_max_year.csv` - Top 3 tháng
4. `4_monthly_average.csv` - Trung bình tháng
5. `5a_monthly_by_year.csv` - Lượng mưa tháng-năm
6. `5b_heavy_rain_days.csv` - Ngày mưa to
7. `5c_rainfall_trend.csv` - Xu hướng năm-sang-năm
8. `6_rainy_periods_islands_gaps.csv` - Đợt mưa liên tục
9. `7_drought_periods.csv` - Đợt hạn hán
10. `8a_monthly_intensity.csv` - Cường độ tháng
11. `8b_intensity_categories.csv` - Phân loại cường độ
12. `8c_recovery_events.csv` - Sự kiện phục hồi

### File Biểu Đồ (7 Files)
Tất cả file PNG được lưu trong thư mục `plots/`:

1. `1_annual_rainfall.png` - Biểu đồ cột lượng mưa năm
2. `4_monthly_average.png` - Biểu đồ đường trung bình tháng
3. `5_monthly_heatmap.png` - Heatmap lượng mưa tháng-năm
4. `6_rainy_periods_top10.png` - Biểu đồ đợt mưa dài nhất
5. `7_drought_periods_top10.png` - Biểu đồ đợt hạn hán dài nhất
6. `8_intensity_distribution.png` - Biểu đồ phân bố cường độ
7. `9_recovery_pattern.png` - Biểu đồ mô hình phục hồi

---

## VII. Kết Luận

Dự án này đã hoàn thành yêu cầu cơ bản về phân tích lượng mưa và áp dụng:

1. Chiến thuật nâng cao để phát hiện các mô hình thời gian
2. Phân tích hai chiều (Drought detection, Intensity analysis)
3. Trực quan hóa chuyên nghiệp (7 biểu đồ)
4. Công nghệ phù hợp (PySpark) với hiệu năng tối ưu