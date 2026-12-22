# Copyright (c) 2023-2025 Microsoft
# Licensed under The MIT License [see LICENSE for details]
#
# V-LLMinimum: tiện ích xử lý văn bản tiếng Việt.
# Chỉ dùng thư viện chuẩn (không import torch/transformers) để kiểm thử độc lập.

import re
import unicodedata
from typing import List, Union

# Mô hình mặc định khi chọn language="vi": XLM-RoBERTa bao phủ tiếng Việt,
# tốt hơn Llama-2 (huấn luyện chủ yếu trên tiếng Anh).
VI_DEFAULT_MODEL = "microsoft/llmlingua-2-xlm-roberta-large-meetingbank"

SUPPORTED_LANGUAGES = ("en", "vi")

# Ranh giới câu: sau . ! ? … rồi khoảng trắng, hoặc một hay nhiều dòng mới.
_SENTENCE_BOUNDARY = re.compile(r"(?<=[.!?…])\s+|\n+")
_TRAILING_TOKEN = re.compile(r"(\S+)\.$")

# Viết tắt tiếng Việt và quốc tế thường gặp. Dấu chấm sau chúng không kết thúc câu.
_ABBREVIATIONS = frozenset(
    {
        "tp", "ts", "ths", "bs", "gs", "pgs", "ps", "dr", "mr", "mrs", "ms",
        "vs", "etc", "tr", "v.v", "sv", "hs", "nxb", "đh", "kts", "ks", "cn",
    }
)

# Từ đệm (interjection) không mang nghĩa: "ừm", "ờm", "ờ", "ơ".
# Cố tình không đưa "ừ" (= đồng ý) vào danh sách vì nó có nghĩa.
_FILLER = re.compile(
    r"(?<!\w)(?:ừ+m+|ờ+m+|ờ+|ơ+)(?!\w)[,.!?]?[ \t]*", re.IGNORECASE
)


def normalize_text(text: str) -> str:
    """
    Chuẩn hoá văn bản để tách từ đúng với tiếng Việt.

    - Unicode NFC: dấu thanh và dấu mũ được gộp thành ký tự đơn. Nếu không,
      regex \\b\\w+\\b tách sai, ví dụ "Tiếng" thành ['Tie', 'ng'].
    - NBSP, zero-width space, BOM được chuẩn hoá; xuống dòng thống nhất thành \\n.
    """
    if not isinstance(text, str):
        return text
    text = unicodedata.normalize("NFC", text)
    text = text.replace("\u00a0", " ").replace("\u200b", "").replace("\ufeff", "")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return text


def normalize_context(context: Union[str, List[str]]) -> Union[str, List[str]]:
    """Áp dụng normalize_text cho một chuỗi hoặc danh sách chuỗi."""
    if isinstance(context, str):
        return normalize_text(context)
    return [normalize_text(c) for c in context]


def remove_fillers(text: str) -> str:
    """
    Bỏ từ đệm ("ừm", "ờm", "ờ", "ơ") trước khi nén. Nếu từ đệm đứng đầu câu,
    chữ cái sau nó được viết hoa lại để giữ đúng dạng câu.
    """
    if not text:
        return text
    out: List[str] = []
    capitalize_at: List[int] = []  # vị trí trong kết quả cần viết hoa
    last = 0
    for match in _FILLER.finditer(text):
        out.append(text[last:match.start()])
        head = "".join(out)
        # Đầu văn bản, đầu dòng, hoặc sau dấu kết câu thì từ đệm ở đầu câu.
        if re.search(r"(^|[\n.!?…]\s*)$", head):
            capitalize_at.append(len(head))
        last = match.end()
    out.append(text[last:])
    chars = list("".join(out))
    for pos in capitalize_at:
        if pos < len(chars):
            chars[pos] = chars[pos].upper()
    cleaned = "".join(chars)
    return re.sub(r"[ \t]{2,}", " ", cleaned)


def _ends_with_abbreviation(segment: str) -> bool:
    """segment kết thúc bằng dấu chấm; kiểm tra từ cuối có phải viết tắt không."""
    match = _TRAILING_TOKEN.search(segment)
    if not match:
        return False
    token = match.group(1).lower().lstrip("(\"'[")
    return token in _ABBREVIATIONS


def split_sentences_vi(text: str) -> List[str]:
    """
    Tách văn bản tiếng Việt thành các câu.

    Kết quả là các đoạn liền nhau, nối lại đúng bằng `text` (không mất ký tự),
    vì bộ nén đối chiếu lại vị trí câu trong văn bản gốc.

    Khác với nltk.sent_tokenize (punkt huấn luyện cho tiếng Anh):
    - không cần tải dữ liệu riêng;
    - không tách sau viết tắt như "TP. Hà Nội", "ThS. Lan", "v.v.".
    """
    if not text:
        return [text]

    pieces: List[str] = []
    start = 0
    for match in _SENTENCE_BOUNDARY.finditer(text):
        end = match.end()
        # Ranh giới sau dấu chấm viết tắt thì không phải kết thúc câu.
        if match.group().isspace() and _ends_with_abbreviation(text[start:match.start()]):
            continue
        # Bỏ qua ranh giới nằm sau đoạn toàn khoảng trắng.
        if text[start:end].strip():
            pieces.append(text[start:end])
            start = end

    if start < len(text):
        tail = text[start:]
        if pieces and not tail.strip():
            pieces[-1] += tail
        else:
            pieces.append(tail)

    return pieces or [text]
