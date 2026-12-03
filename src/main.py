import csv
import os


def tinh_diem_trung_binh(diem_python, diem_csdl):
    return round((diem_python + diem_csdl) / 2, 2)


def xep_loai(diem_tb):
    if diem_tb >= 8.0:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"


def doc_du_lieu(duong_dan):
    if not os.path.exists(duong_dan):
        raise FileNotFoundError(f"Loi: Tep du lieu '{duong_dan}' khong ton tai.")

    danh_sach_sv = []
    with open(duong_dan, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for dong, row in enumerate(reader, start=2):
            try:
                diem_python = float(row["diem_python"])
                diem_csdl = float(row["diem_csdl"])

                if not (0 <= diem_python <= 10 and 0 <= diem_csdl <= 10):
                    raise ValueError(f"Diem khong hop le o dong {dong} (diem phai nam trong khoang 0 den 10).")

                diem_tb = tinh_diem_trung_binh(diem_python, diem_csdl)
                loai = xep_loai(diem_tb)

                danh_sach_sv.append({
                    "ma_sv": row["ma_sv"].strip(),
                    "ho_ten": row["ho_ten"].strip(),
                    "diem_python": diem_python,
                    "diem_csdl": diem_csdl,
                    "diem_tb": diem_tb,
                    "xep_loai": loai
                })
            except KeyError:
                raise ValueError("Loi: Tep CSV thieu cot tieu de bat buoc (ma_sv, ho_ten, diem_python, diem_csdl).")
            except ValueError as e:
                raise ValueError(f"Loi du lieu o dong {dong}: {e}")

    return danh_sach_sv


def main():
    duong_dan_csv = "data/sinhvien.csv"
    duong_dan_bao_cao = "result/baocao.txt"

    try:
        danh_sach_sv = doc_du_lieu(duong_dan_csv)
        if not danh_sach_sv:
            print("Danh sach sinh vien rong.")
            return

        print(f"{'Ma SV':<8} | {'Ho Ten':<18} | {'Python':<6} | {'CSDL':<6} | {'Diem TB':<7} | {'Xep Loai'}")
        print("-" * 68)
        for sv in danh_sach_sv:
            print(
                f"{sv['ma_sv']:<8} | {sv['ho_ten']:<18} | {sv['diem_python']:<6.1f} | "
                f"{sv['diem_csdl']:<6.1f} | {sv['diem_tb']:<7.2f} | {sv['xep_loai']}"
            )

        diem_cao_nhat = max(sv["diem_tb"] for sv in danh_sach_sv)
        sv_cao_nhat = [sv for sv in danh_sach_sv if sv["diem_tb"] == diem_cao_nhat]

        print("\n--- KET QUA THONG KE ---")
        print(f"Tong so sinh vien: {len(danh_sach_sv)}")
        print(f"Diem trung binh cao nhat: {diem_cao_nhat:.2f}")
        print("Sinh vien co diem trung binh cao nhat:")
        for sv in sv_cao_nhat:
            print(f"- {sv['ho_ten']} ({sv['ma_sv']}): {sv['diem_tb']:.2f} - Xep loai: {sv['xep_loai']}")

        os.makedirs(os.path.dirname(duong_dan_bao_cao), exist_ok=True)
        with open(duong_dan_bao_cao, mode="w", encoding="utf-8") as f:
            f.write("BAO CAO QUAN LY DIEM HOC TAP\n")
            f.write("=" * 35 + "\n")
            f.write(f"Tong so sinh vien: {len(danh_sach_sv)}\n")
            f.write(f"Diem trung binh cao nhat: {diem_cao_nhat:.2f}\n")
            f.write("Sinh vien dat ket qua cao nhat:\n")
            for sv in sv_cao_nhat:
                f.write(f"- {sv['ho_ten']} ({sv['ma_sv']}): {sv['diem_tb']:.2f} ({sv['xep_loai']})\n")

        print(f"\nDa luu bao cao vao {duong_dan_bao_cao}")

    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
