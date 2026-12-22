# Copyright (c) 2023-2025 Microsoft
# Licensed under The MIT License [see LICENSE for details]

import re
import unicodedata
import unittest

from vllminimum.vietnamese import (
    VI_DEFAULT_MODEL,
    normalize_context,
    normalize_text,
    remove_fillers,
    split_sentences_vi,
)


class VietnameseTextTester(unittest.TestCase):
    """Kiểm thử không cần tải mô hình: chuẩn hoá Unicode và tách câu tiếng Việt."""

    def test_nfc_makes_word_split_correct(self):
        nfc = "Tiếng Việt được xử lý"
        nfd = unicodedata.normalize("NFD", nfc)
        self.assertNotEqual(nfd, nfc)
        # Đúng như bộ nén dùng để tách từ.
        self.assertEqual(
            re.findall(r"\b\w+\b", normalize_text(nfd)),
            re.findall(r"\b\w+\b", nfc),
        )

    def test_normalize_special_whitespace(self):
        self.assertEqual(normalize_text("a\u00a0b\u200bc\r\nd"), "a bc\nd")

    def test_normalize_context_list_and_str(self):
        nfd = unicodedata.normalize("NFD", "Việt")
        self.assertEqual(normalize_context(nfd), "Việt")
        self.assertEqual(normalize_context([nfd, "abc"]), ["Việt", "abc"])

    def test_split_keeps_text_intact(self):
        samples = [
            "Xin chào. Tôi tên là Minh! Bạn khỏe không? Có.\nDòng mới ở đây.",
            "   Đoạn có khoảng trắng đầu.  Câu tiếp.",
            "Không có dấu câu nào",
            "\n\n\nChỉ có xuống dòng\n\n",
            "",
        ]
        for text in samples:
            with self.subTest(text=text):
                self.assertEqual("".join(split_sentences_vi(text)), text)

    def test_split_decimal_numbers_not_broken(self):
        pieces = split_sentences_vi("Nhiệt độ 38.5 độ. Đã uống thuốc.")
        self.assertEqual(pieces, ["Nhiệt độ 38.5 độ. ", "Đã uống thuốc."])

    def test_split_on_vietnamese_punctuation_and_newlines(self):
        pieces = split_sentences_vi("Bạn khỏe không? Có!\nTốt.")
        self.assertEqual(pieces, ["Bạn khỏe không? ", "Có!\n", "Tốt."])

    def test_abbreviation_does_not_split(self):
        pieces = split_sentences_vi("Gặp TP. Hà Nội hôm nay. ThS. Lan đến muộn!")
        self.assertEqual(pieces, ["Gặp TP. Hà Nội hôm nay. ", "ThS. Lan đến muộn!"])

    def test_remove_fillers_and_recapitalize(self):
        self.assertEqual(remove_fillers("Ừm, tôi nghĩ là ổn. Ờ, được rồi."),
                         "Tôi nghĩ là ổn. Được rồi.")

    def test_remove_fillers_keeps_meaningful_words(self):
        # "ừ" (= đồng ý) không nằm trong danh sách từ đệm nên được giữ lại.
        self.assertEqual(remove_fillers("Ừ, đồng ý."), "Ừ, đồng ý.")

    def test_default_vi_model_is_multilingual(self):
        # XLM-RoBERTa là tokenizer bao phủ tiếng Việt; Llama-2 thì không phù hợp.
        self.assertIn("xlm-roberta", VI_DEFAULT_MODEL)


if __name__ == "__main__":
    unittest.main()
