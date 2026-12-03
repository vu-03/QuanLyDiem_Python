import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):
    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(8.0, 7.0), 7.5)
        self.assertEqual(tinh_diem_trung_binh(10, 10), 10)

    def test_xep_loai(self):
        self.assertEqual(xep_loai(8.0), "Giỏi")
        self.assertEqual(xep_loai(7.0), "Khá")
        self.assertEqual(xep_loai(5.0), "Trung bình")
        self.assertEqual(xep_loai(4.9), "Yếu")


if __name__ == "__main__":
    unittest.main()
