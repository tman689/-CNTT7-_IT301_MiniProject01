def bo_phien_xong(ds_phien):
    # HOAN_THIEN: trả list mới các phiên có trang_thai khác "xong", giữ thứ tự, O(n), không sửa đầu vào
    ket_qua = []
    for phien in ds_phien:
        trang_thai = phien["trang_thai"] if isinstance(phien, dict) else getattr(phien, "trang_thai", None)
        if trang_thai != "xong":
            ket_qua.append(phien)
    return ket_qua