
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cau hinh trang web
st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="📚",
    layout="wide"
)

# Tieu de
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê kết quả học tập.")

# Tao du lieu sinh vien
data = {
    "Ho_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],
    "Chuyen_can": [8.0, 9.0, 7.5, 8.5, 7.0, 8.0, 9.0, 7.5, 8.5, 9.0],
    "Giua_ky": [7.5, 8.5, 7.0, 9.0, 8.0, 6.5, 8.5, 7.0, 8.0, 9.5],
    "Cuoi_ky": [8.5, 9.0, 6.5, 8.5, 7.5, 7.0, 9.0, 8.0, 7.5, 9.0]
}

df = pd.DataFrame(data)

# Tinh diem tong ket
df["Tong_ket"] = (
    df["Chuyen_can"] * 0.2
    + df["Giua_ky"] * 0.3
    + df["Cuoi_ky"] * 0.5
).round(2)

# Xep loai
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 1. Bang diem
st.header("1. BẢNG ĐIỂM SINH VIÊN")

bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang_diem, use_container_width=True)

# 2. Thong ke
st.header("2. THỐNG KÊ KẾT QUẢ")

diem_tb = df["Tong_ket"].mean()
cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_dat = (df["Tong_ket"] >= 5).sum()

cot1, cot2, cot3, cot4 = st.columns(4)

cot1.metric("Điểm trung bình", round(diem_tb, 2))
cot2.metric("Điểm cao nhất", cao_nhat["Tong_ket"])
cot3.metric("Điểm thấp nhất", thap_nhat["Tong_ket"])
cot4.metric("Số sinh viên đạt", so_dat)

st.write("Sinh viên có điểm cao nhất:", cao_nhat["Ho_ten"])
st.write("Sinh viên có điểm thấp nhất:", thap_nhat["Ho_ten"])

# 3. Chon sinh vien
st.header("3. TRA CỨU SINH VIÊN")

ten = st.selectbox(
    "Chọn một sinh viên:",
    df["Ho_ten"].tolist()
)

sv = df[df["Ho_ten"] == ten].iloc[0]

st.subheader("Thông tin sinh viên")
st.write("Họ tên:", sv["Ho_ten"])
st.write("Điểm chuyên cần:", sv["Chuyen_can"])
st.write("Điểm giữa kỳ:", sv["Giua_ky"])
st.write("Điểm cuối kỳ:", sv["Cuoi_ky"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])

# 4. Bieu do
st.header("4. BIỂU ĐỒ ĐIỂM TỔNG KẾT")

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(
    df["Ho_ten"],
    df["Tong_ket"],
    color="cornflowerblue"
)

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Nguyễn Hữu Nga")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)

plt.xticks(rotation=30)
plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# 5. Thong tin nguoi tao
st.divider()
st.caption("Người tạo ứng dụng: [HỌ VÀ TÊN CỦA BẠN]")
st.caption("MSSV: [051208009879]")
