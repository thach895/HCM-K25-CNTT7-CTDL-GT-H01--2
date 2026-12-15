
def tong_phut(ds_phut):
    if len(ds_phut) == 0:
        return 0

    return ds_phut[0] + tong_phut(ds_phut[1:])


def la_doi_xung(ma):
    if len(ma) <= 1:
        return True

    if ma[0] != ma[-1]:
        return False

    return la_doi_xung(ma[1:-1])
