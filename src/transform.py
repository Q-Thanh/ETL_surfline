import pandas as pd

def transform_surf_data(raw_data):
    print("Đang làm sạch và chuyển đổi dữ liệu...")
    
    # Lấy mảng dữ liệu 'wave' từ cục JSON ban đầu
    wave_data = raw_data['data']['wave']
    
    # Dùng pandas để đập phẳng dữ liệu JSON thành dạng Bảng (DataFrame)
    df = pd.json_normalize(wave_data)
    
    # Chỉ giữ lại các cột quan trọng (như trong ảnh bạn chụp)
    columns_to_keep = ['timestamp', 'surf.min', 'surf.max', 'surf.optimalScore']
    df = df[columns_to_keep]
    
    # Đổi tên cột lại cho gọn gàng, chuẩn Database (dùng dấu gạch dưới)
    df.columns = ['timestamp', 'surf_min', 'surf_max', 'optimal_score']
    
    # Chuyển đổi timestamp từ số sang định dạng Ngày-Giờ chuẩn
    df['record_time'] = pd.to_datetime(df['timestamp'], unit='s')
    
    print("✅ Làm sạch THÀNH CÔNG! Dữ liệu dạng bảng trông như sau:")
    print(df.head()) # In ra 5 dòng đầu tiên để kiểm tra
    
    return df