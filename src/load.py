from sqlalchemy import create_engine

def load_to_postgres(df):
    print("Đang kết nối vào Database PostgreSQL...")
    
    # Chuỗi kết nối tới Database trong Docker của bạn
    # Cú pháp: postgresql://username:password@host:port/database_name
    db_url = "postgresql://de_user:de_password@localhost:5432/surf_database"
    
    # Tạo động cơ (engine) kết nối
    engine = create_engine(db_url)
    
    try:
        # Đẩy Bảng dữ liệu (df) vào Database, đặt tên bảng là 'wave_forecast'
        # if_exists='replace' nghĩa là nếu chạy lại, nó sẽ xóa dữ liệu cũ và ghi đè dữ liệu mới.
        df.to_sql('wave_forecast', engine, if_exists='replace', index=False)
        print(" Đã lưu dữ liệu vào bảng 'wave_forecast' trong PostgreSQL THÀNH CÔNG!")
    except Exception as e:
        print(f" LỖI không thể lưu vào Database: {e}")