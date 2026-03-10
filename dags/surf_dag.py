from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

# 1. Cài đặt các thông số mặc định cho DAG
default_args = {
    'owner': 'data_engineer_tuong_lai',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1), # Khai báo ngày bắt đầu trong quá khứ để chạy ngay lập tức
    'retries': 1, # Nếu lỗi thì thử lại 1 lần
    'retry_delay': timedelta(minutes=5), # Đợi 5 phút trước khi thử lại
}

# 2. Khởi tạo cái bảng lịch trình (DAG)
with DAG(
    dag_id='surfline_daily_etl', # Tên của DAG hiển thị trên web
    default_args=default_args,
    description='Luồng ETL tự động lấy dữ liệu sóng biển Surfline',
    schedule_interval='@daily',  # Lịch trình chạy: 1 lần mỗi ngày (tự động lúc nửa đêm)
    catchup=False,
) as dag:

    # 3. Tạo Task (Nhiệm vụ)
    # Chúng ta dùng BashOperator để giả lập việc gõ lệnh trên Terminal giống hệt như bạn gõ bằng tay
    chay_file_python = BashOperator(
        task_id='run_main_python_script',
        bash_command='python /opt/airflow/src/main.py', 
    )

    # Nếu có nhiều task, bạn sẽ nối chúng lại ở đây (VD: task_1 >> task_2)
    # Vì mình đã gộp tất cả trong main.py rồi nên chỉ có 1 task này thôi.
    chay_file_python