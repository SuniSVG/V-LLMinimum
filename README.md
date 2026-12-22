# V-LLMinimum

**Nén prompt tiếng Việt cho LLM.** Rút ngắn văn bản dài để giảm chi phí API và tránh tràn giới hạn token, mà vẫn giữ lại thông tin quan trọng.

V-LLMinimum là bản mở rộng tiếng Việt của họ [LLMLingua](README_en.md) (Microsoft, giấy phép MIT). Nó bổ sung:

- 🇻🇳 **Xử lý tiếng Việt**: chuẩn hoá dấu, tách câu nhận diện viết tắt (TP., ThS., v.v.), lọc từ đệm ("ừm", "ờm").
- 🧑‍⚕️ **12 hồ sơ viết tay** cho các ngành phổ biến, mỗi hồ sơ có system prompt sẵn dùng.
- 🗂️ **342 nghề từ danh mục BLS**, mỗi nghề có system prompt được tạo theo mẫu.
- 💻 **Dòng lệnh** `v-llminimum`.

---

## Mục lục

- [Cài đặt](#cài-đặt)
- [Bắt đầu nhanh](#bắt-đầu-nhanh)
- [Hồ sơ ngành nghề](#hồ-sơ-ngành-nghề)
- [Dòng lệnh](#dòng-lệnh)
- [Dùng trong Python](#dùng-trong-python)
- [Giới hạn cần biết](#giới-hạn-cần-biết)
- [Nguồn dữ liệu và giấy phép](#nguồn-dữ-liệu-và-giấy-phép)

---

## Cài đặt

```bash
pip install v-llminimum
```

Cần Python 3.8 trở lên. Để chạy mô hình nén, nên có GPU; có thể chạy trên CPU nhưng chậm hơn.

> Gói `llmlingua` vẫn được giữ để tương thích ngược, nên `from llmlingua import PromptCompressor` vẫn chạy.

---

## Bắt đầu nhanh

```python
from vllminimum import PromptCompressor
from vllminimum.profiles import get_profile, compress_for_profile

compressor = PromptCompressor(language="vi")
profile = get_profile("y_khoa")

result = compress_for_profile(
    compressor,
    van_ban_dai,                       # văn bản cần nén
    profile,
    question="Cần xét nghiệm gì tiếp theo?",
)

messages = result["messages"]          # [system, user], gửi thẳng tới API chat
print(result["compressed_prompt"])     # ngữ cảnh đã nén
```

`messages` đã gồm system prompt của hồ sơ (không bị nén) và ngữ cảnh đã nén kèm câu hỏi.

---

## Hồ sơ ngành nghề

### Hồ sơ viết tay (12)

| Khoá | Ngành | Khoá | Ngành |
|---|---|---|---|
| `y_khoa` | Y khoa | `marketing` | Marketing |
| `duoc` | Dược | `bao_chi` | Báo chí |
| `luat` | Pháp lý | `tai_chinh` | Tài chính - Ngân hàng |
| `ke_toan` | Kế toán - Kiểm toán | `nhan_su` | Nhân sự |
| `phan_mem` | Phần mềm | `nghien_cuu` | Nghiên cứu khoa học |
| `giao_duc` | Giáo dục | `xay_dung` | Xây dựng |

Mỗi hồ sơ viết tay có system prompt tiếng Việt, tỷ lệ nén mặc định và các ký hiệu cấu trúc cần giữ lại (ví dụ `%`, `:`, `{}`).

### Danh mục 342 nghề

Danh mục lấy từ *Occupational Outlook Handbook* của Cục Thống kê Lao động Hoa Kỳ (BLS), gồm 25 nhóm nghề từ y tế, kỹ thuật, tài chính đến nghệ thuật và quân sự. Mỗi nghề có:

- mô tả công việc theo BLS,
- nhóm nghề (hiển thị bằng tiếng Việt),
- điểm **mức độ phơi nhiễm AI** (0–10) và thông tin học vấn, triển vọng việc làm.

Dùng slug của nghề làm khoá, ví dụ `physicians-and-surgeons`:

```python
from vllminimum.profiles import get_profile
profile = get_profile("physicians-and-surgeons")
```

> **Lưu ý về điểm AI exposure:** đây là ước lượng của LLM, không phải dự đoán chắc chắn. Nó không có nghĩa một nghề sẽ biến mất. Xem phần [Giới hạn](#giới-hạn-cần-biết).

---

## Dòng lệnh

Cài đặt xong, lệnh `v-llminimum` có sẵn.

```bash
# Xem các hồ sơ và nhóm nghề
v-llminimum --list-profiles
v-llminimum --list-categories

# Tìm nghề
v-llminimum --list-occupations --category "Y tế"
v-llminimum --list-occupations --search "teacher"

# Nén một file theo hồ sơ, ghi ra file
v-llminimum ban_ghi.txt --profile y_khoa --rate 0.5 -o ket_qua.txt

# Nén từ stdin, xuất JSON gồm messages và thống kê
cat tai_lieu.txt | v-llminimum --lang vi --remove-fillers --json
```

| Tuỳ chọn | Ý nghĩa |
|---|---|
| `--profile KHOÁ` | Chọn hồ sơ viết tay hoặc nghề trong danh mục |
| `--rate 0.5` | Tỷ lệ nén, từ 0 đến 1. Mặc định theo hồ sơ |
| `--target-token N` | Nén tới số token mục tiêu thay vì tỷ lệ |
| `--question "..."` | Câu hỏi đi kèm ngữ cảnh |
| `--remove-fillers` | Bỏ từ đệm như "ừm", "ờm" |
| `--json` | In JSON gồm messages, nội dung nén và thống kê |
| `-o FILE` | Ghi kết quả ra file |
| `--model TÊN` | Dùng mô hình nén khác |
| `--device cpu` | Chọn thiết bị (`cuda`, `cpu`, `mps`) |

---

## Dùng trong Python

**Nén theo tỷ lệ hoặc số token**

```python
compressor = PromptCompressor(language="vi")
result = compressor.compress_prompt(van_ban, rate=0.5)
# hoặc
result = compressor.compress_prompt(van_ban, target_token=300)
```

**Nén có cấu trúc**, khi muốn giữ nguyên một số đoạn và nén mạnh các đoạn khác. Phần này dùng cú pháp `<llmlingua>` của thư viện gốc và cần mô hình nhân quả (causal LM), không dùng được với LLMLingua-2:

```python
compressor = PromptCompressor("Qwen/Qwen2.5-0.5B", language="vi")
compressed = compressor.structured_compress_prompt(
    "<llmlingua, compress=False>Bệnh nhân nam 45 tuổi.</llmlingua>"
    "<llmlingua, rate=0.4> Đau ngực kéo dài hai giờ, huyết áp 150/95 mmHg...</llmlingua>"
)
```

**Làm sạch trước khi nén**

```python
from vllminimum.vietnamese import normalize_text, remove_fillers, split_sentences_vi

text = remove_fillers(normalize_text(van_ban))
```

---

## Giới hạn cần biết

- **Không thay thế việc đọc bản gốc.** Với liều thuốc, số tiền, điều khoản pháp lý, hãy đối chiếu lại sau khi nén.
- **Không sinh câu trả lời.** V-LLMinimum chỉ rút gọn đầu vào. Câu trả lời vẫn do LLM bạn gọi tạo ra.
- **Chất lượng tiếng Việt chưa được đánh giá chính thức.** LLMLingua-2 được huấn luyện chủ yếu trên tiếng Anh. Hãy thử trên văn bản thật của bạn trước khi triển khai.
- **System prompt là điểm khởi đầu.** Hồ sơ viết tay dựa trên kiến thức chung, chưa đối chiếu với quy định hiện hành. Với y khoa, dược, pháp lý và tài chính, hãy điều chỉnh theo quy trình của tổ chức bạn.
- **Hồ sơ từ danh mục BLS dùng tên và mô tả tiếng Anh.** Chỉ nhãn nhóm nghề và câu chỉ dẫn được dịch sang tiếng Việt.
- **Điểm AI exposure là ước lượng của LLM** (dữ liệu gốc dùng Gemini Flash), không phải dự báo. Nhiều nghề có điểm cao sẽ thay đổi cách làm việc chứ không biến mất.

---

## Nguồn dữ liệu và giấy phép

| Thành phần | Nguồn | Giấy phép |
|---|---|---|
| Mã nén LLMLingua | [microsoft/LLMLingua](https://github.com/microsoft/LLMLingua) | MIT |
| Danh mục nghề (tên, mô tả, học vấn, triển vọng) | [Occupational Outlook Handbook, BLS](https://www.bls.gov/ooh/) | Dữ liệu công của chính phủ Hoa Kỳ |
| Điểm AI exposure, cách chấm và bộ scraper | Repo `jobs` (demo: [karpathy.ai/jobs](https://karpathy.ai/jobs/)); bản đã dùng không kèm file giấy phép | **Cần kiểm tra trước khi phát hành** |
| Hồ sơ viết tay, mã tiếng Việt, README | Dự án này | MIT |

Trước khi phát hành công khai, hãy xác nhận giấy phép của repo `jobs` và ghi rõ nguồn trong gói.

---

## Trích dẫn

Nếu dùng V-LLMinimum trong nghiên cứu, hãy trích dẫn bài báo gốc của LLMLingua. Các trích dẫn đầy đủ (BibTeX) nằm trong [README_en.md](README_en.md).

## Đóng góp

Dự án hoan nghênh góp ý và pull request. Muốn thêm hồ sơ viết tay, mở một issue hoặc sửa `vllminimum/profiles.py` và thêm test tương ứng trong `tests/test_profiles.py`.

Để dựng lại danh mục nghề khi dữ liệu nguồn thay đổi:

```bash
python tools/build_occupation_catalog.py /đường/dẫn/tới/jobs-master
```

Chạy test:

```bash
python -m unittest tests.test_vietnamese tests.test_profiles
```

---

*Dự án gốc LLMLingua của Microsoft. Các mục liên quan đến dịch vụ hoặc thương hiệu Microsoft tuân theo [Quy tắc ứng xử mã nguồn mở của Microsoft](https://opensource.microsoft.com/codeofconduct/).*
