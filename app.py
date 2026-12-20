import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# ============ DỮ LIỆU & XỬ LÝ ============
data = {
    "Họ và tên": ["An", "Bình", "Chi", "Đông", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.0, 7.5, 9.0, 6.5, 8.5, 7.0, 9.5, 6.0, 8.0, 7.5],
    "Giữa kỳ": [7.5, 8.0, 8.5, 7.0, 9.0, 6.5, 9.0, 7.0, 8.5, 8.0],
    "Cuối kỳ": [8.5, 7.0, 9.0, 6.0, 8.0, 7.5, 8.5, 6.5, 9.0, 9.5]
}
df = pd.DataFrame(data)

# Tính điểm tổng kết
df["Tổng kết"] = (
    0.20 * df["Chuyên cần"] +
    0.30 * df["Giữa kỳ"] +
    0.50 * df["Cuối kỳ"]
).round(2)

# Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# Thống kê
trung_binh_lop = df["Tổng kết"].mean().round(2)
cao_nhat = df.loc[df["Tổng kết"].idxmax()]
thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_sv_dat = len(df[df["Tổng kết"] >= 5.0])

# ============ GIAO DIỆN ============
st.set_page_config(page_title="Quản Lý Điểm Sinh Viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.markdown("---")

# Bảng điểm
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)
st.markdown("---")

# Thống kê
st.subheader("Thông tin thống kê")
col1, col2, col3, col4 = st.columns(4)
col1.info(f"**Điểm TB lớp:**\n{trung_binh_lop}")
col2.success(f"**Cao nhất:**\n{cao_nhat['Họ và tên']}\n{cao_nhat['Tổng kết']} điểm")
col3.warning(f"**Thấp nhất:**\n{thap_nhat['Họ và tên']}\n{thap_nhat['Tổng kết']} điểm")
col4.info(f"**Số SV đạt:**\n{so_sv_dat}/10")
st.markdown("---")

# Chọn sinh viên
st.subheader("Chi tiết điểm từng sinh viên")
chon_ten = st.selectbox("Chọn sinh viên:", df["Họ và tên"].tolist())
sv = df[df["Họ và tên"] == chon_ten].iloc[0]

a1, a2, a3, a4, a5 = st.columns(5)
a1.metric("Chuyên cần", sv["Chuyên cần"])
a2.metric("Giữa kỳ", sv["Giữa kỳ"])
a3.metric("Cuối kỳ", sv["Cuối kỳ"])
a4.metric("Tổng kết", sv["Tổng kết"])
a5.subheader(f" {sv['Xếp loại']}")
st.markdown("---")

# Biểu đồ
st.subheader("Biểu đồ điểm tổng kết 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(df["Họ và tên"], df["Tổng kết"], color="#4A90E2")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlim(0, 10)
plt.gca().invert_yaxis()
st.pyplot(fig)
st.markdown("---")

# Thông tin người tạo
st.markdown(
    "<p style='font-size:11px; color:#888; text-align:right;'>"
    "Người tạo: Phạm Thị Cẩm Thu - 082308008758"
    "</p>",
    unsafe_allow_html=True
)