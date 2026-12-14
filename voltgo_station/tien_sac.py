def tien_sac(kwh, bang_gia=BANG_GIA):
    # HOAN_THIEN: tính đệ quy theo từng bậc trong bang_gia
    if kwh <= 0 or not bang_gia:
        return 0

    gioi_han, don_gia = bang_gia[0]
    con_lai = bang_gia[1:]

    if gioi_han is None:
        return kwh * don_gia + tien_sac(0, con_lai)

    so_kwh_bac = kwh if kwh < gioi_han else gioi_han
    kwh_sau_bac = kwh - so_kwh_bac
    return so_kwh_bac * don_gia + tien_sac(kwh_sau_bac, con_lai)
