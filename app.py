import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Dữ liệu 10 sinh viên
data = {
    "Họ tên": ["An", "Bình", "Chi", "Đông", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyên cần": [8.0, 7.5, 9.0, 6.5, 8.5, 7.0, 9.5, 6.0, 8.0, 7.5],
    "Giữa kỳ": [7.0, 6.5, 8.5, 5.5, 8.0, 6.0, 9.0, 5.0, 7.5, 7.0],
    "Cuối kỳ": [8.5, 7.0, 9.0, 6.0, 9.0, 7.5, 9.5, 5.5, 8.0, 8.5]
}

df = pd.DataFrame(data)

# Tính điểm tổng kết
df["Tổng kết"] = (df["Chuyên cần"]*0.2 + df["Giữa kỳ"]*0.3 + df["Cuối kỳ"]*0.5).round(2)

# Hàm xếp loại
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

# Giao diện Streamlit
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Bảng điểm
st.subheader("📋 Bảng điểm chi tiết")
st.dataframe(df, use_container_width=True)

# Thống kê
st.subheader("📊 Thống kê lớp")
diem_tb = df["Tổng kết"].mean()
cao_nhat = df.loc[df["Tổng kết"].idxmax()]
thap_nhat = df.loc[df["Tổng kết"].idxmin()]
so_dat = len(df[df["Tổng kết"] >= 5.0])

st.info(f"Điểm trung bình của lớp: {diem_tb:.2f}")
st.success(f"Cao nhất: {cao_nhat['Họ tên']} — {cao_nhat['Tổng kết']:.2f} điểm")
st.warning(f"Thấp nhất: {thap_nhat['Họ tên']} — {thap_nhat['Tổng kết']:.2f} điểm")
st.metric("Số sinh viên đạt", f"{so_dat}/{len(df)}")

# Chọn sinh viên
st.subheader("🔍 Tra cứu thông tin sinh viên")
chon_ten = st.selectbox("Chọn sinh viên", df["Họ tên"])
sv_chon = df[df["Họ tên"] == chon_ten].iloc[0]

st.write(f"**Họ tên:** {sv_chon['Họ tên']}")
st.write(f"Chuyên cần: {sv_chon['Chuyên cần']}")
st.write(f"Giữa kỳ: {sv_chon['Giữa kỳ']}")
st.write(f"Cuối kỳ: {sv_chon['Cuối kỳ']}")
st.write(f"**Điểm tổng kết:** {sv_chon['Tổng kết']}")
st.write(f"**Xếp loại:** {sv_chon['Xếp loại']}")

# Biểu đồ
st.subheader("📈 Biểu đồ điểm tổng kết 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 6))
ax.bar(df["Họ tên"], df["Tổng kết"], color="#4A90E2")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_title("Điểm tổng kết 10 sinh viên")
plt.xticks(rotation=45)
st.pyplot(fig)

# Thông tin người tạo
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<p style='font-size:12px; color:gray; text-align:center;'>Tên: Cẩm Thu — 082308008758", unsafe_allow_html=True)
