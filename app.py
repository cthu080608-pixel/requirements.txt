import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. CẤU HÌNH TRANG WEB
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

# 2. TIÊU ĐỀ
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê điểm học tập")

# 3. TẠO DỮ LIỆU MẪU
data = {
    "Ho_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],
    "Chuyen_can": [8, 9, 7, 10, 8, 6, 9, 8, 7, 10],
    "Giua_ky": [7, 8, 8, 9, 7, 6, 9, 8, 8, 9],
    "Cuoi_ky": [8, 9, 7, 9, 8, 7, 9, 8, 8, 10]
}

df = pd.DataFrame(data)

# 4. TÍNH ĐIỂM TỔNG KẾT
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

# 5. XẾP LOẠI SINH VIÊN
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 6. HIỂN THỊ BẢNG ĐIỂM
st.subheader("Bảng điểm sinh viên")
bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})
st.dataframe(bang_diem, use_container_width=True, hide_index=True)

# 7. THỐNG KÊ
st.subheader("Thống kê kết quả học tập")
col1, col2, col3 = st.columns(3)
col1.metric("Điểm trung bình", f"{df['Tong_ket'].mean():.2f}")
col2.metric("Số sinh viên đạt", int((df["Tong_ket"] >= 5).sum()))
col3.metric("Tổng số sinh viên", len(df))

# 8. SINH VIÊN CÓ ĐIỂM CAO NHẤT VÀ THẤP NHẤT
st.subheader("Kết quả nổi bật")
max_sv = df.loc[df["Tong_ket"].idxmax()]
min_sv = df.loc[df["Tong_ket"].idxmin()]

st.write(
    f"Sinh viên có điểm cao nhất: **{max_sv['Ho_ten']}** "
    f"({max_sv['Tong_ket']:.2f} điểm)"
)
st.write(
    f"Sinh viên có điểm thấp nhất: **{min_sv['Ho_ten']}** "
    f"({min_sv['Tong_ket']:.2f} điểm)"
)

# 9. CHỌN SINH VIÊN VÀ HIỂN THỊ CHI TIẾT
st.subheader("Tra cứu điểm sinh viên")
ten_sv = st.selectbox("Chọn sinh viên:", df["Ho_ten"].tolist())
sv = df.loc[df["Ho_ten"] == ten_sv].iloc[0]

c1, c2, c3 = st.columns(3)
c1.metric("Chuyên cần", f"{sv['Chuyen_can']:.1f}")
c2.metric("Giữa kỳ", f"{sv['Giua_ky']:.1f}")
c3.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.1f}")

st.write(f"**Điểm tổng kết:** {sv['Tong_ket']:.2f}")
st.write(f"**Xếp loại:** {sv['Xep_loai']}")

# 10. BIỂU ĐỒ CỘT ĐIỂM TỔNG KẾT
st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.invert_yaxis()
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

# 11. THÔNG TIN NGƯỜI TẠO ỨNG DỤNG
st.divider()
st.caption("Người tạo ứng dụng: Lê Yến Vy")
st.caption("MSSV: Vui lòng thay bằng mã số sinh viên của bạn")
