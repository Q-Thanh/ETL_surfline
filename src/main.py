from extract import extract_surf_data
from transform import transform_surf_data
from load import load_to_postgres

if __name__ == "__main__":
    print("=== BẮT ĐẦU CHẠY ETL PIPELINE ===")
    
    # 1. Extract
    raw_json = extract_surf_data()
    
    if raw_json:
        # 2. Transform
        clean_df = transform_surf_data(raw_json)
        
        # 3. Load
        load_to_postgres(clean_df)
        
    print("=== PIPELINE HOÀN THÀNH KẾT THÚC ===")