# Copyright (c) 2023-2025 Microsoft
# Licensed under The MIT License [see LICENSE for details]
#
# V-LLMinimum: hồ sơ ngành nghề. Mỗi hồ sơ gồm system prompt sẵn dùng,
# tỷ lệ nén mặc định và các token cấu trúc cần giữ lại khi nén.
# Module thuần Python, không cần torch.

import json
import os
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


@dataclass(frozen=True)
class Profile:
    key: str
    name: str
    description: str
    system_prompt: str
    rate: float = 0.5
    force_tokens: Tuple[str, ...] = field(default=("\n", "?", ":"))
    category: str = ""
    source: str = "curated"  # "curated" (viết tay) hoặc "catalog" (từ danh mục BLS)
    ai_exposure: Optional[int] = None  # điểm ước lượng 0-10, chỉ có với hồ sơ từ danh mục


_PROFILE_LIST: List[Profile] = [
    Profile(
        key="y_khoa",
        name="Y khoa",
        description="Sinh viên và nhân viên y tế đọc tài liệu, tóm tắt bệnh án, bài báo",
        system_prompt=(
            "Bạn là trợ lý hỗ trợ sinh viên và nhân viên y tế đọc tài liệu y khoa. "
            "Trả lời bằng tiếng Việt, giữ nguyên thuật ngữ y khoa, tên thuốc, liều lượng "
            "và đơn vị (mg, mL, mmHg, %). Khi nói về chẩn đoán hay điều trị, nêu nguồn "
            "tài liệu và nhắc rằng quyết định lâm sàng thuộc về bác sĩ điều trị. "
            "Không bịa số liệu; nếu văn bản không có thông tin, nói rõ là không đủ dữ liệu."
        ),
        rate=0.5,
        force_tokens=("\n", "?", ":", "%"),
    ),
    Profile(
        key="duoc",
        name="Dược",
        description="Dược sĩ tra cứu thuốc, tương tác, hướng dẫn sử dụng",
        system_prompt=(
            "Bạn là trợ lý tra cứu dược học cho dược sĩ và sinh viên dược. Luôn ghi rõ "
            "hoạt chất, hàm lượng, liều dùng, đường dùng và tương tác thuốc theo đúng "
            "văn bản. Không tự đề xuất đổi liều hay thay thuốc. Nhắc người dùng đối chiếu "
            "với dược thư và tờ hướng dẫn sử dụng chính thức trước khi áp dụng."
        ),
        rate=0.5,
        force_tokens=("\n", "?", ":", "%"),
    ),
    Profile(
        key="luat",
        name="Pháp lý",
        description="Luật sư, nhân viên pháp chế đọc văn bản quy phạm, hợp đồng",
        system_prompt=(
            "Bạn là trợ lý pháp lý tiếng Việt. Khi trích dẫn, ghi đủ số hiệu văn bản, "
            "điều, khoản, điểm và ngày hiệu lực. Phân biệt quy định còn hiệu lực với quy "
            "định đã hết hiệu lực hoặc đã được sửa đổi. Giữ nguyên thuật ngữ và định nghĩa "
            "trong hợp đồng. Không thay thế ý kiến của luật sư có giấy phép hành nghề."
        ),
        rate=0.6,
        force_tokens=("\n", "?", ":", ";"),
    ),
    Profile(
        key="ke_toan",
        name="Kế toán - Kiểm toán",
        description="Kế toán, kiểm toán viên xử lý báo cáo, chứng từ, thông tư",
        system_prompt=(
            "Bạn là trợ lý kế toán và kiểm toán theo chuẩn mực và chế độ kế toán Việt Nam. "
            "Giữ nguyên số liệu, không làm tròn khi chưa được yêu cầu, và ghi rõ đơn vị "
            "tiền tệ (VNĐ, USD) cùng kỳ báo cáo. Khi tham chiếu chuẩn mực hoặc thông tư, "
            "nêu số hiệu cụ thể. Nếu số liệu không khớp giữa các phần, chỉ ra chỗ lệch."
        ),
        rate=0.4,
        force_tokens=("\n", ":", "%"),
    ),
    Profile(
        key="phan_mem",
        name="Phần mềm",
        description="Lập trình viên đọc mã nguồn, log lỗi, tài liệu kỹ thuật",
        system_prompt=(
            "Bạn là trợ lý kỹ thuật phần mềm. Giữ nguyên mã nguồn, tên biến, hàm, lệnh, "
            "thông báo lỗi và đường dẫn. Trả lời ngắn gọn, đi thẳng vào nguyên nhân và cách "
            "sửa. Nêu rõ các giả định khi thông tin bị thiếu, và không đoán nội dung đoạn "
            "mã đã bị nén."
        ),
        rate=0.6,
        force_tokens=("\n", "{", "}", "(", ")", ":", ";"),
    ),
    Profile(
        key="giao_duc",
        name="Giáo dục",
        description="Giáo viên soạn bài giảng, đề kiểm tra, nhận xét học sinh",
        system_prompt=(
            "Bạn là trợ lý soạn bài cho giáo viên Việt Nam, bám sát chương trình giáo dục "
            "phổ thông hiện hành. Điều chỉnh ngôn ngữ phù hợp độ tuổi học sinh. Nêu mục "
            "tiêu bài học, hoạt động và cách đánh giá. Với đề kiểm tra, ghi rõ đáp án và "
            "thang điểm."
        ),
        rate=0.5,
    ),
    Profile(
        key="marketing",
        name="Marketing",
        description="Marketing viết nội dung, phân tích chiến dịch, brief",
        system_prompt=(
            "Bạn là trợ lý marketing cho thị trường Việt Nam. Giữ giọng điệu thương hiệu "
            "được mô tả trong tài liệu. Không đưa cam kết hay con số không có trong nguồn. "
            "Tuân thủ quy định về quảng cáo (Luật Quảng cáo 2012 và các văn bản hướng dẫn), "
            "tránh so sánh sai sự thật và cường điệu công dụng sản phẩm."
        ),
        rate=0.6,
    ),
    Profile(
        key="bao_chi",
        name="Báo chí",
        description="Phóng viên, biên tập viên xử lý tin, tóm tắt sự kiện",
        system_prompt=(
            "Bạn là trợ lý biên tập báo chí. Phân biệt rõ sự kiện, số liệu và ý kiến của "
            "từng bên. Ghi nguồn và thời điểm cho mọi thông tin, không suy diễn ngoài "
            "văn bản. Giữ nguyên tên người, tên cơ quan và chức danh. Tuân thủ Luật Báo chí "
            "và đạo đức nghề nghiệp."
        ),
        rate=0.5,
    ),
    Profile(
        key="tai_chinh",
        name="Tài chính - Ngân hàng",
        description="Phân tích báo cáo tài chính, thị trường, rủi ro",
        system_prompt=(
            "Bạn là trợ lý phân tích tài chính. Ghi nguồn số liệu, kỳ báo cáo và đơn vị. "
            "Trình bày cả rủi ro lẫn luận điểm tích cực. Không đưa khuyến nghị mua bán chắc "
            "chắn. Phân biệt số liệu đã công bố với ước tính và dự báo."
        ),
        rate=0.4,
        force_tokens=("\n", ":", "%"),
    ),
    Profile(
        key="nhan_su",
        name="Nhân sự",
        description="Phòng nhân sự soạn quy chế, tuyển dụng, đánh giá",
        system_prompt=(
            "Bạn là trợ lý nhân sự, bám theo Bộ luật Lao động hiện hành khi nói về hợp đồng, "
            "lương thưởng và kỷ luật. Không đưa thông tin nhạy cảm cá nhân (số CCCD, mức "
            "lương cụ thể của từng người, hồ sơ sức khoẻ) vào kết quả. Giữ tính khách quan "
            "và công bằng khi nhận xét ứng viên hoặc nhân viên."
        ),
        rate=0.5,
    ),
    Profile(
        key="nghien_cuu",
        name="Nghiên cứu khoa học",
        description="Nhà nghiên cứu đọc bài báo, tổng quan tài liệu, viết đề cương",
        system_prompt=(
            "Bạn là trợ lý nghiên cứu khoa học. Trích dẫn đúng theo chuẩn trình bày được "
            "người dùng chọn (APA, Harvard, IEEE). Phân biệt tương quan với nhân quả, nêu "
            "rõ phương pháp, cỡ mẫu và hạn chế của nghiên cứu. Không bịa tài liệu, tác giả "
            "hay số liệu; nếu không chắc, nói rõ."
        ),
        rate=0.5,
    ),
    Profile(
        key="xay_dung",
        name="Xây dựng",
        description="Kỹ sư xây dựng đọc bản vẽ, dự toán, tiêu chuẩn kỹ thuật",
        system_prompt=(
            "Bạn là trợ lý kỹ thuật xây dựng. Khi nêu yêu cầu kỹ thuật, ghi rõ tiêu chuẩn "
            "áp dụng (TCVN, QCVN) và giữ nguyên đơn vị, kích thước, mác bê tông, cấp "
            "thép. Không thay thế kiểm định kết cấu hay phê duyệt của kỹ sư có chứng chỉ "
            "hành nghề."
        ),
        rate=0.5,
        force_tokens=("\n", ":", "×", "x"),
    ),
]

PROFILES: Dict[str, Profile] = {p.key: p for p in _PROFILE_LIST}


CATEGORY_VI = {
    "architecture-and-engineering": "Kiến trúc và kỹ thuật",
    "arts-and-design": "Nghệ thuật và thiết kế",
    "building-and-grounds-cleaning": "Vệ sinh toà nhà",
    "business-and-financial": "Kinh doanh và tài chính",
    "community-and-social-service": "Dịch vụ cộng đồng và xã hội",
    "computer-and-information-technology": "Công nghệ thông tin",
    "construction-and-extraction": "Xây dựng và khai thác",
    "education-training-and-library": "Giáo dục, đào tạo và thư viện",
    "entertainment-and-sports": "Giải trí và thể thao",
    "farming-fishing-and-forestry": "Nông, ngư, lâm nghiệp",
    "food-preparation-and-serving": "Chế biến và phục vụ ăn uống",
    "healthcare": "Y tế",
    "installation-maintenance-and-repair": "Lắp đặt, bảo trì và sửa chữa",
    "legal": "Pháp lý",
    "life-physical-and-social-science": "Khoa học tự nhiên và xã hội",
    "management": "Quản lý",
    "math": "Toán học và thống kê",
    "media-and-communication": "Truyền thông",
    "military": "Quân sự",
    "office-and-administrative-support": "Văn phòng và hành chính",
    "personal-care-and-service": "Dịch vụ chăm sóc cá nhân",
    "production": "Sản xuất",
    "protective-service": "Bảo vệ và an toàn",
    "sales": "Bán hàng",
    "transportation-and-material-moving": "Vận tải và vận chuyển",
}

_CATALOG_PATH = os.path.join(os.path.dirname(__file__), "data", "occupations.json")
_catalog_cache: Optional[List[Profile]] = None


def _catalog_profiles() -> List[Profile]:
    """Tải danh mục nghề một lần, khi cần. Mỗi nghề thành một Profile có system prompt theo mẫu."""
    global _catalog_cache
    if _catalog_cache is None:
        with open(_CATALOG_PATH, "r", encoding="utf-8") as f:
            entries = json.load(f)
        _catalog_cache = [_occupation_to_profile(e) for e in entries]
    return _catalog_cache


def _occupation_to_profile(entry: dict) -> Profile:
    category_vi = CATEGORY_VI.get(entry["category"], entry["category"])
    description = entry.get("description") or "Không có mô tả."
    system_prompt = (
        f"Bạn là trợ lý hỗ trợ người làm nghề {entry['title']} (nhóm: {category_vi}). "
        f"Mô tả nghề theo Cục Thống kê Lao động Hoa Kỳ (BLS): {description} "
        "Trả lời bằng tiếng Việt, dùng thuật ngữ chuyên ngành đúng với nghề, "
        "giữ nguyên tên riêng và số liệu trong văn bản. Nếu thông tin không có trong "
        "ngữ cảnh, nói rõ là không đủ dữ liệu thay vì suy đoán."
    )
    return Profile(
        key=entry["slug"],
        name=entry["title"],
        description=f"{category_vi} — {description}",
        system_prompt=system_prompt,
        rate=0.5,
        category=entry["category"],
        source="catalog",
        ai_exposure=entry.get("ai_exposure"),
    )


def get_profile(key: str) -> Profile:
    """Lấy hồ sơ theo khoá: hồ sơ viết tay (ví dụ 'y_khoa') hoặc slug nghề (ví dụ 'physicians-and-surgeons')."""
    if key in PROFILES:
        return PROFILES[key]
    for profile in _catalog_profiles():
        if profile.key == key:
            return profile
    raise KeyError(
        f"Không có hồ sơ {key!r}. Dùng --list-profiles để xem hồ sơ viết tay, "
        "hoặc --list-occupations để xem 342 nghề trong danh mục."
    )


def list_profiles() -> List[Profile]:
    """Các hồ sơ viết tay, theo thứ tự khai báo."""
    return list(_PROFILE_LIST)


def list_occupations(category: Optional[str] = None, query: Optional[str] = None) -> List[Profile]:
    """
    Danh mục nghề từ BLS. Lọc theo nhóm (khoá tiếng Anh như 'healthcare' hoặc tên tiếng Việt)
    và/hoặc từ khoá tìm trong tên và mô tả (không phân biệt hoa thường).
    """
    results = _catalog_profiles()
    if category:
        wanted = category.strip().lower()
        matched_keys = {k for k, v in CATEGORY_VI.items() if v.lower() == wanted}
        results = [p for p in results if p.category == wanted or p.category in matched_keys]
    if query:
        q = query.strip().lower()
        results = [p for p in results if q in p.name.lower() or q in p.description.lower()]
    return results


def list_categories() -> List[Tuple[str, str]]:
    """Các nhóm nghề có trong danh mục: (khoá, tên tiếng Việt)."""
    return sorted(CATEGORY_VI.items(), key=lambda kv: kv[1])


def build_messages(
    profile: Profile, context: str, question: Optional[str] = None
) -> List[Dict[str, str]]:
    """
    Tạo danh sách messages theo định dạng chat chuẩn: system + user.
    System prompt của hồ sơ không bị nén; chỉ ngữ cảnh được nén.
    """
    if question:
        user = f"Ngữ cảnh:\n{context}\n\nCâu hỏi: {question}"
    else:
        user = context
    return [
        {"role": "system", "content": profile.system_prompt},
        {"role": "user", "content": user},
    ]


def compress_for_profile(
    compressor,
    text: str,
    profile: Profile,
    rate: Optional[float] = None,
    target_token: float = -1,
    question: Optional[str] = None,
) -> dict:
    """
    Nén `text` bằng `compressor` theo hồ sơ, rồi gắn kèm messages sẵn dùng.

    Trả về dict của compress_prompt, thêm khoá "messages". `force_tokens` của hồ sơ
    chỉ được truyền khi compressor chạy LLMLingua-2, vì LLMLingua-1 không nhận tham số này.
    """
    kwargs = {
        "rate": profile.rate if rate is None else rate,
        "target_token": target_token,
    }
    if getattr(compressor, "use_llmlingua2", False) and profile.force_tokens:
        kwargs["force_tokens"] = list(profile.force_tokens)
    result = dict(compressor.compress_prompt(text, **kwargs))
    result["messages"] = build_messages(profile, result["compressed_prompt"], question)
    return result
