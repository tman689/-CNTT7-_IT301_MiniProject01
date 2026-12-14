from collections import deque
from ctdl import LinkedQueue


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.gan_day = deque(maxlen=5)
        self._uu_tien_lien_tiep = 0

    def so_xe_cho(self):
        return (self.hang_uu_tien.size(), self.hang_thuong.size())

    def _co_trong_hang(self, bien_so):
        return (bien_so in self.hang_uu_tien.to_list()) or (bien_so in self.hang_thuong.to_list())

    def _parse_pin(self, pin_text):
        if isinstance(pin_text, bool):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if isinstance(pin_text, int):
            pin = pin_text
        elif isinstance(pin_text, str):
            s = pin_text.strip()
            if not s.isdigit():
                raise ValueError("Pin phải là số nguyên từ 0 đến 100")
            pin = int(s)
        else:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if pin < 0 or pin > 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        return pin

    def xe_den(self, bien_so_text, pin_text):
        # HOAN_THIEN
        try:
            bien_so = chuan_hoa_bien_so(bien_so_text)
        except Exception as exc:
            raise ValueError("Biển số không hợp lệ") from exc

        pin = self._parse_pin(pin_text)

        if self._co_trong_hang(bien_so):
            raise ValueError("Xe đã có trong hàng chờ")

        if pin < 20:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)
        self.hang_thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        # HOAN_THIEN
        if self.hang_uu_tien.is_empty() and self.hang_thuong.is_empty():
            return None

        if self._uu_tien_lien_tiep >= 3 and not self.hang_thuong.is_empty():
            xe = self.hang_thuong.dequeue()
            self._uu_tien_lien_tiep = 0
        elif not self.hang_uu_tien.is_empty():
            xe = self.hang_uu_tien.dequeue()
            self._uu_tien_lien_tiep += 1
        else:
            xe = self.hang_thuong.dequeue()
            self._uu_tien_lien_tiep = 0

        self.gan_day.append(xe)
        return xe

    def roi_hang(self, bien_so_text):
        # HOAN_THIEN
        try:
            bien_so = chuan_hoa_bien_so(bien_so_text)
        except Exception as exc:
            raise ValueError("Biển số không hợp lệ") from exc

        if self.hang_uu_tien.roi_hang(bien_so):
            return True
        return self.hang_thuong.roi_hang(bien_so)