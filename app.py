
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. TIEU DE
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. TAO DU LIEU 10 SINH VIEN
data = {
    "Ho_va_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],
    "Chuyen_can": [8, 9, 7, 8, 9, 6, 8, 7, 9, 10],
    "Giua_ky": [7, 8, 6, 9, 8, 7, 9, 8, 7, 9],
    "Cuoi_ky": [8, 9, 7, 8, 9, 8, 9, 7, 8, 10]
}

df = pd.DataFrame(data)

# 3. TINH DIEM TONG KET
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

# 4. XEP LOAI
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 5. HIEN THI BANG DIEM
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)

# 6. THONG KE
st.subheader("Thống kê kết quả")

diem_tb = df["Tong_ket"].mean()
sinh_vien_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sinh_vien_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()

col1, col2 = st.columns(2)

with col1:
    st.metric("Điểm trung bình lớp", round(diem_tb, 2))
    st.metric("Số sinh viên đạt", int(so_sinh_vien_dat))

with col2:
    st.write("**Điểm cao nhất:**", sinh_vien_cao_nhat["Ho_va_ten"])
    st.write("**Điểm thấp nhất:**", sinh_vien_thap_nhat["Ho_va_ten"])

# 7. CHON SINH VIEN
st.subheader("Tra cứu điểm sinh viên")

ten = st.selectbox("Chọn sinh viên", df["Ho_va_ten"])

sv = df[df["Ho_va_ten"] == ten].iloc[0]

st.write("**Họ và tên:**", sv["Ho_va_ten"])
st.write("**Điểm chuyên cần:**", sv["Chuyen_can"])
st.write("**Điểm giữa kỳ:**", sv["Giua_ky"])
st.write("**Điểm cuối kỳ:**", sv["Cuoi_ky"])
st.write("**Điểm tổng kết:**", round(sv["Tong_ket"], 2))
st.write("**Xếp loại:**", sv["Xep_loai"])

# 8. BIEU DO
st.subheader("Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df["Ho_va_ten"], df["Tong_ket"])
ax.set_title("ĐIỂM TỔNG KẾT CỦA SINH VIÊN")
ax.set_xlabel("Họ và tên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)

plt.tight_layout()
st.pyplot(fig)

# 9. THONG TIN NGUOI THUC HIEN
st.markdown("---")
st.caption("Người thực hiện: Đỗ Thị Như Ý")
st.caption("MSSV: 051308012693")
