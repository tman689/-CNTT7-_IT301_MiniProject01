from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_ngoai_le():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    try:
        q.dequeue()
        assert False, "Kỳ vọng IndexError khi dequeue hàng đợi rỗng"
    except IndexError as exc:
        assert str(exc) == "hàng đợi rỗng"


def test_queue_mot_phan_tu_va_them_lai():
    q = LinkedQueue()
    q.enqueue("51K-111.11")
    assert q.size() == 1
    assert q.head.value == "51K-111.11"
    assert q.tail.value == "51K-111.11"
    assert q.dequeue() == "51K-111.11"
    assert q.is_empty() is True
    assert q.head is None and q.tail is None

    q.enqueue("51K-222.22")
    q.enqueue("51K-333.33")
    assert q.to_list() == ["51K-222.22", "51K-333.33"]


def test_queue_roi_hang_cac_vi_tri():
    # Trường hợp phần tử duy nhất
    q1 = LinkedQueue()
    q1.enqueue("A")
    assert q1.roi_hang("A") is True
    assert q1.is_empty() is True
    assert q1.head is None and q1.tail is None
    assert q1.roi_hang("A") is False

    # Trường hợp đầu, giữa, cuối
    q2 = LinkedQueue()
    for x in ["D", "G", "C"]:
        q2.enqueue(x)
    assert q2.roi_hang("D") is True
    assert q2.to_list() == ["G", "C"]
    assert q2.head.value == "G"

    q2.enqueue("M")
    assert q2.roi_hang("C") is True
    assert q2.to_list() == ["G", "M"]
    assert q2.tail.value == "M"


def test_stack_push_pop_peek_clear():
    s = LinkedStack()
    assert s.is_empty() is True
    try:
        s.pop()
        assert False
    except IndexError as exc:
        assert str(exc) == "ngăn xếp rỗng"

    try:
        s.peek()
        assert False
    except IndexError as exc:
        assert str(exc) == "ngăn xếp rỗng"

    s.push(10)
    s.push(20)
    assert s.size() == 2
    assert s.peek() == 20
    assert s.pop() == 20
    assert s.pop() == 10
    assert s.is_empty() is True

    s.push(30)
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0


def test_lich_sac_dat_huy_hoan_tac_lam_lai():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None

    lich.dat_lich("51K-100.01")
    lich.dat_lich("51K-100.02")
    assert lich.ds_lich == ["51K-100.01", "51K-100.02"]

    try:
        lich.dat_lich("51K-100.01")
        assert False
    except ValueError as exc:
        assert str(exc) == "Xe đã có lịch sạc"

    assert lich.huy_lich("51K-100.01") is True
    assert lich.ds_lich == ["51K-100.02"]
    assert lich.huy_lich("51K-999.99") is False

    assert lich.hoan_tac() == "51K-100.01"
    assert lich.ds_lich == ["51K-100.01", "51K-100.02"]

    assert lich.lam_lai() == "51K-100.01"
    assert lich.ds_lich == ["51K-100.02"]


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-100.01")
    lich.dat_lich("51K-100.02")
    assert lich.hoan_tac() == "51K-100.02"
    # Thao tác mới thành công làm mất các thao tác chờ làm lại
    lich.dat_lich("51K-100.03")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-100.01", "51K-100.03"]