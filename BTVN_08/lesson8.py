import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "DejaVu Sans"

# ==========================================
# BÀI 1: Đọc và kiểm tra dữ liệu
# ==========================================
print("=== BÀI 1: ĐỌC VÀ KIỂM TRA DỮ LIỆU ===")
# File thực tế là sinhvien.csv (cùng thư mục với lesson8.py).
# Nếu đổi tên file thành "sinhvien" (không đuôi .csv), sửa thành "./sinhvien".
df = pd.read_csv("./sinhvien.csv")

print("5 dòng đầu tiên:")
print(df.head())
print(f"\nSố dòng: {df.shape[0]} | Số cột: {df.shape[1]}")

print("\nSố sinh viên theo từng lớp:")
print(df["class"].value_counts().sort_index())

subjects = ["giải tích", "triết", "dstt"]
print("\nSố điểm thiếu của từng môn:")
print(df[subjects].isnull().sum())


# ==========================================
# BÀI 2: Tính điểm trung bình và lọc sinh viên
# ==========================================
print("\n=== BÀI 2: TÍNH ĐIỂM TRUNG BÌNH VÀ LỌC SINH VIÊN ===")
# Cộng trực tiếp 3 cột (vector hóa như NumPy): thiếu ít nhất 1 môn -> average là NaN
df["average"] = (df["giải tích"] + df["triết"] + df["dstt"]) / 3

valid_students = df.dropna(subset=["average"])
missing_avg_count = df["average"].isnull().sum()
print(f"Số sinh viên đủ điểm: {len(valid_students)}")
print(f"Số sinh viên chưa tính được average: {missing_avg_count}")

# Chỉ làm tròn khi hiển thị
top3 = valid_students.sort_values(by="average", ascending=False).head(3)
print("\nTop 3 sinh viên có điểm trung bình cao nhất:")
print(top3[["name", "class", "average"]].to_string(index=False, float_format="%.2f"))


# ==========================================
# BÀI 3: Xử lý điểm thiếu trên bản sao
# ==========================================
print("\n=== BÀI 3: XỬ LÝ ĐIỂM THIẾU TRÊN BẢN SAO ===")
df_filled = df.copy()

medians = df_filled[subjects].median()
print("Trung vị dùng để điền cho từng môn:")
print(medians)

df_filled[subjects] = df_filled[subjects].fillna(medians)
df_filled["average"] = (
    df_filled["giải tích"] + df_filled["triết"] + df_filled["dstt"]
) / 3

print(f"Số giá trị average còn thiếu trong df_filled: {df_filled['average'].isnull().sum()}")
print(f"Số giá trị average còn thiếu trong df gốc: {df['average'].isnull().sum()}")

# Kiểm tra sự thay đổi điểm trung bình của 12 sinh viên đủ điểm
max_diff = (df_filled.loc[valid_students.index, "average"] - valid_students["average"]).abs().max()
print(f"Độ lệch tối đa của 12 sinh viên đủ điểm sau khi điền: {max_diff}")

print("\n3 sinh viên được ước tính điểm average sau khi điền:")
filled_3 = df_filled[df["average"].isnull()][["name", "class", "giải tích", "triết", "dstt", "average"]]
print(filled_3.to_string(index=False, float_format="%.2f"))


# ==========================================
# BÀI 4: Tổng hợp và vẽ biểu đồ (Cột + Histogram)
# ==========================================
print("\n=== BÀI 4: TỔNG HỢP ĐIỂM DSTT THEO LỚP (df GỐC) ===")
dstt_stats = df.groupby("class")["dstt"].agg(so_diem_co="count", diem_tb="mean")
print(dstt_stats)

dstt_valid = df["dstt"].dropna()
bins = [0, 2, 4, 6, 8, 10]
hist_counts, _ = np.histogram(dstt_valid, bins=bins)
print(f"Tần số histogram theo khoảng {bins}: {hist_counts.tolist()}")

fig1, axes1 = plt.subplots(1, 2, figsize=(11, 4.2), layout="constrained")

bar_colors = ["#4C78A8", "#F58518", "#54A24B"]
bars1 = axes1[0].bar(
    dstt_stats.index, dstt_stats["diem_tb"],
    color=bar_colors, edgecolor="black", linewidth=0.6
)
axes1[0].set_title("Điểm DSTT trung bình theo lớp")
axes1[0].set_xlabel("Lớp")
axes1[0].set_ylabel("Điểm trung bình")
axes1[0].set_ylim(0, 10)
axes1[0].grid(axis="y", alpha=0.3)
for bar, val in zip(bars1, dstt_stats["diem_tb"]):
    axes1[0].text(bar.get_x() + bar.get_width() / 2, val + 0.2, f"{val:.2f}",
                  ha="center", va="bottom", fontsize=9.5, fontweight="bold")

n_hist, _, patches = axes1[1].hist(
    dstt_valid, bins=bins, edgecolor="black", color="skyblue"
)
axes1[1].set_title(f"Phân bố điểm DSTT (n = {len(dstt_valid)})")
axes1[1].set_xlabel("Khoảng điểm")
axes1[1].set_ylabel("Số sinh viên")
axes1[1].set_xticks(bins)
axes1[1].set_ylim(0, max(n_hist) + 1.5)
axes1[1].grid(axis="y", alpha=0.3)
for count, patch in zip(n_hist, patches):
    axes1[1].text(patch.get_x() + patch.get_width() / 2, count + 0.15, f"{int(count)}",
                  ha="center", va="bottom", fontsize=9, fontweight="bold")

fig1.savefig("bao_cao_diem.png", dpi=150, bbox_inches="tight")
plt.show()


# ==========================================
# BÀI 5: Biểu đồ đường so sánh giờ tự học
# ==========================================
print("\n=== BÀI 5: BIỂU ĐỒ ĐƯỜNG GIỜ TỰ HỌC ===")
tuan = [1, 2, 3, 4, 5]
gio_an = [3, 5, 4, 6, 8]
gio_binh = [2, 3, 5, 5, 6]
print(f"Tuần 3: Binh ({gio_binh[2]}h) - An ({gio_an[2]}h) = {gio_binh[2] - gio_an[2]}h")
print(f"Tuần 5: An ({gio_an[4]}h) - Binh ({gio_binh[4]}h) = {gio_an[4] - gio_binh[4]}h")

fig2, ax2 = plt.subplots(figsize=(8, 4.2), layout="constrained")
ax2.plot(tuan, gio_an, color="tab:blue", marker="o", linewidth=2, markersize=7, label="An")
ax2.plot(tuan, gio_binh, color="tab:orange", marker="s", linewidth=2, markersize=7, label="Binh")
ax2.set_title("Số giờ tự học của An và Binh trong 5 tuần")
ax2.set_xlabel("Tuần")
ax2.set_ylabel("Số giờ tự học")
ax2.set_xticks(tuan)
ax2.set_ylim(0, 9.5)
ax2.legend(loc="upper left")
ax2.grid(alpha=0.3)

for x, y in zip(tuan, gio_an):
    offset = -0.58 if x == 3 else 0.30
    ax2.text(x, y + offset, f"{y}", ha="center", color="tab:blue", fontsize=9.5, fontweight="bold")
for x, y in zip(tuan, gio_binh):
    offset = 0.30 if x == 3 else -0.58
    ax2.text(x, y + offset, f"{y}", ha="center", color="tab:orange", fontsize=9.5, fontweight="bold")

fig2.savefig("gio_tu_hoc.png", dpi=150, bbox_inches="tight")
plt.show()


# ==========================================
# BÀI 6: Scatter điểm Giải tích và DSTT theo lớp
# ==========================================
df_scatter = df.dropna(subset=["giải tích", "dstt"])
corr = df_scatter["giải tích"].corr(df_scatter["dstt"])
print(f"\n=== BÀI 6: SCATTER HAI MÔN (df GỐC) ===")
print(f"Số sinh viên đủ điểm Giải tích và DSTT: {len(df_scatter)}")
print(f"Hệ số tương quan Pearson r = {corr:.4f}")

class_colors = {"AI01": "tab:blue", "AI02": "tab:orange", "AI03": "tab:green"}

fig3, ax3 = plt.subplots(figsize=(7, 5.2), layout="constrained")
for class_name, color in class_colors.items():
    sub = df_scatter[df_scatter["class"] == class_name]
    ax3.scatter(
        sub["giải tích"], sub["dstt"],
        color=color, label=f"{class_name} (n={len(sub)})",
        s=75, edgecolor="white", linewidth=0.7, clip_on=False, zorder=3
    )

ax3.set_title(f"Tương quan điểm Giải tích và DSTT theo lớp (n = {len(df_scatter)})", pad=12)
ax3.set_xlabel("Điểm Giải tích")
ax3.set_ylabel("Điểm DSTT")
ax3.set_xlim(0, 10)
ax3.set_ylim(0, 10)
ax3.set_xticks(np.arange(0, 11, 2))
ax3.set_yticks(np.arange(0, 11, 2))
ax3.legend(title="Lớp", loc="upper left")
ax3.grid(alpha=0.3)

fig3.savefig("diem_hai_mon.png", dpi=150, bbox_inches="tight")
plt.show()


# ==========================================
# LÀM THÊM: Tổng hợp 4 biểu đồ (2 hàng x 2 cột)
# ==========================================
fig_all, ax_all = plt.subplots(2, 2, figsize=(12, 9), layout="constrained")

bars_all = ax_all[0, 0].bar(
    dstt_stats.index, dstt_stats["diem_tb"],
    color=bar_colors, edgecolor="black", linewidth=0.6
)
ax_all[0, 0].set_title("Điểm DSTT trung bình theo lớp")
ax_all[0, 0].set_xlabel("Lớp")
ax_all[0, 0].set_ylabel("Điểm trung bình")
ax_all[0, 0].set_ylim(0, 10)
ax_all[0, 0].grid(axis="y", alpha=0.3)
for bar, val in zip(bars_all, dstt_stats["diem_tb"]):
    ax_all[0, 0].text(bar.get_x() + bar.get_width() / 2, val + 0.2, f"{val:.2f}",
                      ha="center", va="bottom", fontsize=9, fontweight="bold")

n_hist_all, _, patches_all = ax_all[0, 1].hist(
    dstt_valid, bins=bins, edgecolor="black", color="skyblue"
)
ax_all[0, 1].set_title(f"Phân bố điểm DSTT (n = {len(dstt_valid)})")
ax_all[0, 1].set_xlabel("Khoảng điểm")
ax_all[0, 1].set_ylabel("Số sinh viên")
ax_all[0, 1].set_xticks(bins)
ax_all[0, 1].set_ylim(0, max(n_hist_all) + 1.5)
ax_all[0, 1].grid(axis="y", alpha=0.3)
for count, patch in zip(n_hist_all, patches_all):
    ax_all[0, 1].text(patch.get_x() + patch.get_width() / 2, count + 0.15, f"{int(count)}",
                      ha="center", va="bottom", fontsize=9, fontweight="bold")

ax_all[1, 0].plot(tuan, gio_an, color="tab:blue", marker="o", linewidth=2, label="An")
ax_all[1, 0].plot(tuan, gio_binh, color="tab:orange", marker="s", linewidth=2, label="Binh")
ax_all[1, 0].set_title("Số giờ tự học của An và Binh")
ax_all[1, 0].set_xlabel("Tuần")
ax_all[1, 0].set_ylabel("Số giờ")
ax_all[1, 0].set_xticks(tuan)
ax_all[1, 0].set_ylim(0, 9.5)
ax_all[1, 0].legend(loc="upper left")
ax_all[1, 0].grid(alpha=0.3)

for class_name, color in class_colors.items():
    sub = df_scatter[df_scatter["class"] == class_name]
    ax_all[1, 1].scatter(
        sub["giải tích"], sub["dstt"],
        color=color, label=f"{class_name} (n={len(sub)})",
        s=65, edgecolor="white", linewidth=0.6, clip_on=False, zorder=3
    )
ax_all[1, 1].set_title(f"Điểm Giải tích và DSTT theo lớp (n = {len(df_scatter)})", pad=10)
ax_all[1, 1].set_xlabel("Điểm Giải tích")
ax_all[1, 1].set_ylabel("Điểm DSTT")
ax_all[1, 1].set_xlim(0, 10)
ax_all[1, 1].set_ylim(0, 10)
ax_all[1, 1].set_xticks(np.arange(0, 11, 2))
ax_all[1, 1].set_yticks(np.arange(0, 11, 2))
ax_all[1, 1].legend(title="Lớp", loc="upper left")
ax_all[1, 1].grid(alpha=0.3)

fig_all.suptitle("Tổng quan phân tích điểm sinh viên (Buổi 08)", fontsize=14, fontweight="bold")
fig_all.savefig("tong_quan_diem.png", dpi=150, bbox_inches="tight")
plt.show()


# ==========================================
# XUẤT FILE KẾT QUẢ
# ==========================================
df_filled.to_csv("sinhvien_ketqua.csv", index=False, encoding="utf-8-sig")
print("\nĐã lưu sinhvien_ketqua.csv và 4 file ảnh PNG thành công!")

# ==========================================
# NHẬN XÉT
# ==========================================
# - Bài 5 (Giờ tự học): An tăng mạnh từ 3 giờ (tuần 1) lên 8 giờ (tuần 5) dù có giảm nhẹ ở tuần 3 xuống 4 giờ; Binh tăng đều và ổn định hơn từ 2 giờ lên 6 giờ (giữ nguyên mức 5 giờ ở tuần 3 và tuần 4).
# - Bài 6 (Scatter hai môn): Điểm Giải tích và DSTT có tương quan dương rất mạnh (r ≈ 0.97), các chấm gần như nằm dọc theo đường đi lên; AI01 và AI02 tập trung ở nhóm điểm khá - giỏi (6.0 - 10.0), trong khi AI03 thấp hơn hẳn (1.5 - 7.5).
# - Câu hỏi 1 (Lớp có điểm DSTT trung bình cao nhất): Lớp AI02 cao nhất với 8.40 điểm (trên 5 sinh viên có điểm), tiếp theo là AI01 với 7.875 điểm (trên 4 sinh viên có điểm), thấp nhất là AI03 với 4.20 điểm (trên 5 sinh viên có điểm).
# - Câu hỏi 2 (Điền điểm thiếu có làm thay đổi điểm trung bình của từng sinh viên không): Không làm thay đổi điểm trung bình của 12 sinh viên đã đủ điểm từ đầu (độ lệch = 0.0); chỉ bổ sung điểm average ước tính cho 3 sinh viên bị thiếu 1 môn (Dang Van G: 7.42, Bui Thi H: 7.25, Do Van I: 6.58).