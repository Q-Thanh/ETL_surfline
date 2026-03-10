import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

# 1. Cài đặt giao diện trang web
st.set_page_config(page_title="Surfline Dashboard", layout="wide")
st.title(" Bảng Điều Khiển Dự Báo Sóng Biển Surfline")
st.markdown("Dự án ETL End-to-End tự động hóa bằng Airflow & PostgreSQL")

# 2. Kết nối vào nhà kho Database
db_url = "postgresql://de_user:de_password@localhost:5432/surf_database"
engine = create_engine(db_url)

# 3. Kéo dữ liệu từ Database ra ngoài
@st.cache_data # Lệnh này giúp web chạy nhanh hơn bằng cách nhớ dữ liệu
def load_data():
    # Dùng lệnh SQL để lấy hết dữ liệu và sắp xếp theo thời gian
    query = "SELECT * FROM wave_forecast ORDER BY record_time"
    df = pd.read_sql(query, engine)
    return df

df = load_data()

# 4. Vẽ biểu đồ nếu có dữ liệu
if not df.empty:
    st.subheader(" Biểu đồ biến động chiều cao sóng")
    
    # Dùng Plotly vẽ biểu đồ 2 đường Min và Max
    fig = px.line(df, x='record_time', y=['surf_min', 'surf_max'],
                  labels={'record_time': 'Thời gian', 'value': 'Chiều cao sóng', 'variable': 'Chỉ số'},
                  color_discrete_map={'surf_min': 'blue', 'surf_max': 'red'})
    
    # Hiển thị biểu đồ lên web
    st.plotly_chart(fig, use_container_width=True)
    
    # Hiển thị thêm cái bảng dữ liệu gốc ở dưới cho chuyên nghiệp
    st.subheader(" Dữ liệu chi tiết từ Database")
    st.dataframe(df)
else:
    st.warning("Hiện chưa có dữ liệu nào trong Database. Hãy chạy luồng ETL trước nhé!")