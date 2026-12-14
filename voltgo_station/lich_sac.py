from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []
        self._lich_su = LinkedStack()
        self._lam_lai = LinkedStack()

    def dat_lich(self, bien_so):
        # HOAN_THIEN
        if bien_so in self.ds_lich:
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat", bien_so))
        self._lam_lai.clear()
        return bien_so

    def huy_lich(self, bien_so):
        # HOAN_THIEN
        for idx, bs in enumerate(self.ds_lich):
            if bs == bien_so:
                self.ds_lich.pop(idx)
                self._lich_su.push(("huy", bien_so, idx))
                self._lam_lai.clear()
                return True
        return False

    def hoan_tac(self):
        # HOAN_THIEN
        if self._lich_su.is_empty():
            return None
        action = self._lich_su.pop()
        if action[0] == "dat":
            _, bien_so = action
            if bien_so in self.ds_lich:
                self.ds_lich.remove(bien_so)
            self._lam_lai.push(action)
            return bien_so
        elif action[0] == "huy":
            _, bien_so, vi_tri = action
            vi_tri = max(0, min(vi_tri, len(self.ds_lich)))
            self.ds_lich.insert(vi_tri, bien_so)
            self._lam_lai.push(action)
            return bien_so
        return None

    def lam_lai(self):
        # HOAN_THIEN
        if self._lam_lai.is_empty():
            return None
        action = self._lam_lai.pop()
        if action[0] == "dat":
            _, bien_so = action
            if bien_so not in self.ds_lich:
                self.ds_lich.append(bien_so)
            self._lich_su.push(action)
            return bien_so
        elif action[0] == "huy":
            _, bien_so, vi_tri = action
            if bien_so in self.ds_lich:
                self.ds_lich.remove(bien_so)
            self._lich_su.push(action)
            return bien_so
        return None
