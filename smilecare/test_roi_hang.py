
from hang_doi import LinkedQueue


def test_roi_benh_nhan_cuoi_hang():
    q = LinkedQueue()

    q.enqueue("BN01")
    q.enqueue("BN02")
    q.enqueue("BN03")

    ket_qua = q.roi_hang("BN03")

    assert ket_qua == True
    assert q.to_list() == ["BN01", "BN02"]
    assert q.size() == 2


def test_roi_benh_nhan_dau_hang():
    q = LinkedQueue()

    q.enqueue("BN01")
    q.enqueue("BN02")
    q.enqueue("BN03")

    ket_qua = q.roi_hang("BN01")

    assert ket_qua == True
    assert q.to_list() == ["BN02", "BN03"]
    assert q.size() == 2
