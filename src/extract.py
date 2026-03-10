import requests
import json

def extract_surf_data():
    # ID của bãi biển Pipeline, Hawaii trên Surfline
    spot_id = "5842041f4e65fad6a7708890" 
    # Link API lấy dự báo sóng trong 1 ngày
    url = f"https://services.surfline.com/kbyg/spots/forecasts/wave?spotId={spot_id}&days=1"
    
    print(f"Đang lấy dữ liệu từ Surfline API...")
    
    # Gửi yêu cầu lấy dữ liệu
    response = requests.get(url)
    
    # Kiểm tra xem API có trả lời thành công không (Mã 200 là OK)
    if response.status_code == 200:
        data = response.json()
        print(" Lấy dữ liệu THÀNH CÔNG! Dưới đây là dữ liệu thô của 1 mốc thời gian:")
        
        # In thử bản ghi đầu tiên ra màn hình để xem nó có hình thù thế nào
        print(json.dumps(data['data']['wave'][0], indent=4))
        
        return data
    else:
        print(f" LỖI: Không thể lấy dữ liệu. Mã lỗi: {response.status_code}")
        return None

if __name__ == "__main__":
    extract_surf_data()