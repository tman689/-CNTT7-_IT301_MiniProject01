from do_hieu_nang import do_goi_het
from lich_sac import LichSac
from tien_sac import dinh_dang_tien, tien_sac
from tram_sac import TramSac


def _format_ds(items):
    if not items:
        return "trống"
    return ", ".join(str(x) for x in items)


def _in_lich_sac(lich):
    print(f"Lịch sạc: {_format_ds(lich.ds_lich)}")


def main():
    tram = TramSac()
    lich = LichSac()

    # HOAN_THIEN: giữ khung menu có sẵn và xử lý toàn bộ 11 chức năng (0-10)
    while True:
        print("===== VOLTGO - QUẢN LÝ TRẠM SẠC =====")
        print("1. Xe đến trạm")
        print("2. Gọi xe vào trụ sạc")
        print("3. Xe rời hàng chờ")
        print("4. Xem hàng chờ")
        print("5. Đặt lịch sạc")
        print("6. Huỷ lịch sạc")
        print("7. Hoàn tác lịch")
        print("8. Làm lại lịch")
        print("9. Tính tiền sạc")
        print("10. Đo hiệu năng")
        print("0. Thoát")

        lua_chon_text = input("Chọn chức năng (0-10): ").strip()
        try:
            if not lua_chon_text or lua_chon_text.lstrip("-").isdigit() is False:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
                print()
                continue

            chon = int(lua_chon_text)
            if chon == 0:
                print("Tạm biệt!")
                print()
                break
            elif chon == 1:
                bien_so_in = input("Biển số: ")
                pin_in = input("Phần trăm pin: ")
                loai, bs = tram.xe_den(bien_so_in, pin_in)
                ten_hang = "hàng ưu tiên" if loai == "uu_tien" else "hàng thường"
                print(f"Đã xếp {bs} vào {ten_hang}.")
            elif chon == 2:
                xe = tram.goi_xe()
                if xe is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {xe} vào trụ sạc.")
            elif chon == 3:
                bien_so_in = input("Biển số: ")
                try:
                    bs_chuan = chuan_hoa_bien_so(bien_so_in)
                except Exception:
                    bs_chuan = bien_so_in.strip()
                if tram.roi_hang(bien_so_in):
                    print(f"Xe {bs_chuan} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
            elif chon == 4:
                uu_tien_ds = tram.hang_uu_tien.to_list()
                thuong_ds = tram.hang_thuong.to_list()
                gan_day_ds = list(tram.gan_day)
                print(f"Ưu tiên ({len(uu_tien_ds)}): {_format_ds(uu_tien_ds)}")
                print(f"Thường ({len(thuong_ds)}): {_format_ds(thuong_ds)}")
                print(f"Vừa gọi: {_format_ds(gan_day_ds)}")
            elif chon == 5:
                bien_so_in = input("Biển số: ")
                try:
                    bs = lich.dat_lich(bien_so_in)
                except ValueError as exc:
                    print(f"Lỗi: {exc}")
                else:
                    print(f"Đã đặt lịch cho {bs}.")
                    _in_lich_sac(lich)
            elif chon == 6:
                bien_so_in = input("Biển số: ")
                if lich.huy_lich(bien_so_in):
                    print(f"Đã huỷ lịch của {bien_so_in}.")
                else:
                    print("Lỗi: Không có lịch của xe này")
                _in_lich_sac(lich)
            elif chon == 7:
                bs = lich.hoan_tac()
                if bs is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bs}.")
                _in_lich_sac(lich)
            elif chon == 8:
                bs = lich.lam_lai()
                if bs is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bs}.")
                _in_lich_sac(lich)
            elif chon == 9:
                kwh_text = input("Số kWh: ").strip()
                if not kwh_text.isdigit():
                    print("Lỗi: Số kWh phải là số nguyên từ 1 đến 200")
                else:
                    kwh = int(kwh_text)
                    if kwh < 1 or kwh > 200:
                        print("Lỗi: Số kWh phải là số nguyên từ 1 đến 200")
                    else:
                        tong = tien_sac(kwh)
                        print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tong)}đ")
            elif chon == 10:
                bang = do_goi_het([20000, 40000, 80000])
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, ms_list, ms_linked, ms_deque in bang:
                    print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError as exc:
            print(f"Lỗi: {exc}")
        print()


if __name__ == "__main__":
    main()