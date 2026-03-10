#  Surfline Wave Forecast Data Pipeline (ETL End-to-End)

## Tổng quan dự án (Project Overview)
Dự án này là một hệ thống đường ống dữ liệu (Data Pipeline) hoàn chỉnh từ đầu đến cuối (End-to-End). Hệ thống tự động thu thập dữ liệu dự báo sóng biển từ API của Surfline, tiến hành làm sạch, biến đổi, lưu trữ vào Data Warehouse (PostgreSQL) và trực quan hóa dữ liệu trên Dashboard tương tác. 

Toàn bộ quy trình được điều phối tự động hàng ngày bởi **Apache Airflow** và được đóng gói hoàn toàn trong môi trường **Docker** để đảm bảo tính nhất quán khi triển khai.

## Kiến trúc hệ thống (Architecture)
Quá trình luân chuyển dữ liệu được thiết kế theo chuẩn ETL:

1. **Extract (Khai thác):** Kéo dữ liệu dự báo sóng (dạng JSON lồng nhau) từ `Surfline API` bằng thư viện `requests`.
2. **Transform (Biến đổi):** Sử dụng `pandas` để đập phẳng cấu trúc JSON, lọc các trường dữ liệu cần thiết (chiều cao sóng min/max, điểm tối ưu) và chuẩn hóa định dạng thời gian (từ Epoch sang Datetime).
3. **Load (Tải):** Đẩy dữ liệu đã làm sạch vào cơ sở dữ liệu `PostgreSQL` thông qua `SQLAlchemy`.
4. **Orchestration (Điều phối):** `Apache Airflow` quản lý luồng công việc (DAG), tự động kích hoạt tiến trình ETL mỗi ngày (@daily).
5. **Visualization (Trực quan hóa):** `Streamlit` và `Plotly` truy vấn dữ liệu trực tiếp từ PostgreSQL để hiển thị Dashboard biểu đồ đường theo thời gian thực.

## Công nghệ sử dụng (Tech Stack)
* **Ngôn ngữ lập trình:** Python 3
* **Xử lý dữ liệu:** Pandas
* **Cơ sở dữ liệu (Data Warehouse):** PostgreSQL
* **Điều phối luồng (Orchestration):** Apache Airflow
* **Triển khai (Containerization):** Docker & Docker Compose
* **Trực quan hóa (Dashboard):** Streamlit, Plotly
## Kết quả đạt được (Screenshots)

### 1. Luồng ETL chạy thành công trên Apache Airflow
Đây là minh chứng cho việc hệ thống được lập lịch và điều phối tự động không lỗi.
![Airflow DAG Success Graph](image/airflow_success.jpg)

### 2. Dữ liệu được lưu trữ chuẩn xác trong PostgreSQL
Dữ liệu thô từ API đã được làm sạch và lưu vào bảng `wave_forecast`.
![PostgreSQL Data Selection](image/postgres_data.jpg)

### 3. Dashboard Trực quan hóa (Streamlit)
Giao diện người dùng cuối, hiển thị biến động sóng theo thời gian thực.
![Streamlit Dashboard Darkmode](image/dashboard_streamlit.jpg)
## Cấu trúc thư mục (Project Structure)
```text
surf_portfolio/
├── dags/
│   └── surf_etl_dag.py        # File kịch bản lập lịch của Airflow
├── src/
│   ├── extract.py             # Script lấy dữ liệu từ API
│   ├── transform.py           # Script làm sạch dữ liệu bằng Pandas
│   ├── load.py                # Script đẩy dữ liệu vào PostgreSQL
│   ├── main.py                # File chạy tổng hợp luồng ETL
│   └── dashboard.py           # File giao diện web Streamlit
├── docker-compose.yml         # File cấu hình hạ tầng Docker (Postgres & Airflow)
└── README.md

