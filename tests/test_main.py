import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))
from main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):
    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(8.0, 7.5), 7.75)
        self.assertEqual(tinh_diem_trung_binh(9.0, 8.5), 8.75)
        self.assertEqual(tinh_diem_trung_binh(5.0, 5.5), 5.25)

    def test_xep_loai(self):
        self.assertEqual(xep_loai(8.0), "Gioi")
        self.assertEqual(xep_loai(8.75), "Gioi")
        self.assertEqual(xep_loai(6.5), "Kha")
        self.assertEqual(xep_loai(7.75), "Kha")
        self.assertEqual(xep_loai(5.0), "Trung binh")
        self.assertEqual(xep_loai(6.4), "Trung binh")
        self.assertEqual(xep_loai(4.9), "Yeu")


if __name__ == "__main__":
    unittest.main()
