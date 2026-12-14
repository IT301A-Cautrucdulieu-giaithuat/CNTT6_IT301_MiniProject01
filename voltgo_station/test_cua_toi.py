"""Bộ test tự viết cho Nhóm A (ctdl.py và lich_sac.py)."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_mot_phan_tu():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    try:
        q.dequeue()
        assert False, "Phải báo IndexError khi dequeue hàng rỗng"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"

    q.enqueue("51K-111.11")
    assert q.size() == 1
    assert q.dequeue() == "51K-111.11"
    assert q.is_empty() is True
    assert q.head is None and q.tail is None


def test_queue_lay_het_roi_them_lai():
    q = LinkedQueue()
    q.enqueue("A")
    q.enqueue("B")
    assert q.dequeue() == "A"
    assert q.dequeue() == "B"
    assert q.head is None and q.tail is None and q.size() == 0

    q.enqueue("C")
    assert q.peek() == "C"
    assert q.size() == 1
    assert q.to_list() == ["C"]


def test_queue_roi_hang_cac_vi_tri():
    q = LinkedQueue()
    assert q.roi_hang("X") is False

    q.enqueue("ONLY")
    assert q.roi_hang("ONLY") is True
    assert q.head is None and q.tail is None and q.size() == 0

    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True   # xóa đầu
    assert q.head.value == "B" and q.size() == 3
    assert q.roi_hang("D") is True   # xóa cuối
    assert q.tail.value == "C" and q.size() == 2
    assert q.roi_hang("C") is True   # xóa cuối còn lại
    assert q.head.value == "B" and q.tail.value == "B" and q.size() == 1


def test_stack_bien_va_clear():
    s = LinkedStack()
    for fn in (s.pop, s.peek):
        try:
            fn()
            assert False, "Phải báo IndexError khi ngăn xếp rỗng"
        except IndexError as e:
            assert str(e) == "ngăn xếp rỗng"

    s.push(10)
    s.push(20)
    assert s.size() == 2
    s.clear()
    assert s.is_empty() is True and s.size() == 0 and s.head is None


def test_lich_sac_trung_va_huy_khong_co():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-999.99") is False

    lich.dat_lich("51K-111.11")
    try:
        lich.dat_lich("51K-111.11")
        assert False, "Phải báo ValueError khi đặt trùng biển số"
    except ValueError as e:
        assert str(e) == "Xe đã có lịch sạc"


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thực hiện thao tác mới sau khi hoàn tác -> phải mất khả năng làm lại 51K-222.22
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]