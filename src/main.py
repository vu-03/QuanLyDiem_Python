import csv
import os

THU_MUC_GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_DU_LIEU = os.path.join(THU_MUC_GOC, "data", "sinhvien.csv")
FILE_BAO_CAO = os.path.join(THU_MUC_GOC, "result", "baocao.txt")


def tinh_diem_trung_binh(diem_python, diem_csdl):
    """Điểm trung bình = (Điểm Python + Điểm CSDL) / 2."""
    return (diem_python + diem_csdl) / 2


def xep_loai(diem_tb):
    """Xếp loại theo điểm trung bình."""
    if diem_tb >= 8.0:
        return "Giỏi"
    if diem_tb >= 6.5:
        return "Khá"
    if diem_tb >= 5.0:
        return "Trung bình"
    return "Yếu"


def doc_du_lieu(duong_dan):
    """Đọc file CSV, trả về danh sách sinh viên hợp lệ (hoặc None nếu lỗi file)."""
    danh_sach = []
    try:
        with open(duong_dan, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for so_dong, dong in enumerate(reader, start=2):
                try:
                    diem_py = float(dong["diem_python"])
                    diem_cs = float(dong["diem_cSDL"])
                except (ValueError, TypeError, KeyError):
                    print(f"Dòng {so_dong}: điểm không hợp lệ, bỏ qua.")
                    continue
                if not (0 <= diem_py <= 10 and 0 <= diem_cs <= 10):
                    print(f"Dòng {so_dong}: điểm phải từ 0 đến 10, bỏ qua.")
                    continue
                danh_sach.append({
                    "ma_sv": dong["ma_sv"],
                    "ho_ten": dong["ho_ten"],
                    "diem_python": diem_py,
                    "diem_csdl": diem_cs,
                })
    except FileNotFoundError:
        print(f"Không tìm thấy tệp dữ liệu: {duong_dan}")
        return None
    return danh_sach


def tim_sinh_vien_cao_nhat(danh_sach):
    return max(
        danh_sach,
        key=lambda sv: tinh_diem_trung_binh(sv["diem_python"], sv["diem_csdl"]),
    )


def in_bang(danh_sach):
    dong = [f"{'Ma SV':<8}{'Ho ten':<20}{'Python':>8}{'CSDL':>8}{'DTB':>8}  Xep loai"]
    for sv in danh_sach:
        tb = tinh_diem_trung_binh(sv["diem_python"], sv["diem_csdl"])
        dong.append(
            f"{sv['ma_sv']:<8}{sv['ho_ten']:<20}{sv['diem_python']:>8.1f}"
            f"{sv['diem_csdl']:>8.1f}{tb:>8.2f}  {xep_loai(tb)}"
        )
    return "\n".join(dong)


def tao_bao_cao(danh_sach):
    cao_nhat = tim_sinh_vien_cao_nhat(danh_sach)
    tb_max = tinh_diem_trung_binh(cao_nhat["diem_python"], cao_nhat["diem_csdl"])
    return "\n".join([
        "BÁO CÁO THỐNG KÊ ĐIỂM",
        f"Tổng số sinh viên: {len(danh_sach)}",
        f"Điểm trung bình cao nhất: {tb_max:.2f}",
        f"Sinh viên đạt kết quả cao nhất: {cao_nhat['ma_sv']} - {cao_nhat['ho_ten']}",
    ])


def main():
    danh_sach = doc_du_lieu(FILE_DU_LIEU)
    if not danh_sach:
        print("Không có dữ liệu hợp lệ để xử lý.")
        return
    print(in_bang(danh_sach))
    print()
    bao_cao = tao_bao_cao(danh_sach)
    print(bao_cao)
    os.makedirs(os.path.dirname(FILE_BAO_CAO), exist_ok=True)
    with open(FILE_BAO_CAO, "w", encoding="utf-8") as f:
        f.write(bao_cao + "\n")
    print(f"\nĐã lưu báo cáo vào {FILE_BAO_CAO}")


if __name__ == "__main__":
    main()
