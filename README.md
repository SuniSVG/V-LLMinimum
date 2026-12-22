<div style="display: flex; align-items: center;">
    <div style="width: 100px; margin-right: 10px; height:auto;" align="left">
        <img src="images/LLMLingua_logo.png" alt="LLMLingua" width="100" align="left">
    </div>
    <div style="flex-grow: 1;" align="center">
        <h2 align="center">V-LLMinimum | Nén prompt tiếng Việt cho LLM</h2>
    </div>
</div>

<p align="center">
    | <a href="https://llmlingua.com/"><b>Trang dự án</b></a> |
    <a href="https://aclanthology.org/2023.emnlp-main.825/"><b>LLMLingua</b></a> |
    <a href="https://aclanthology.org/2024.acl-long.91/"><b>LongLLMLingua</b></a> |
    <a href="https://aclanthology.org/2024.findings-acl.57/"><b>LLMLingua-2</b></a> |
    <a href="https://huggingface.co/spaces/microsoft/LLMLingua"><b>Demo LLMLingua</b></a> |
    <a href="https://huggingface.co/spaces/microsoft/LLMLingua-2"><b>Demo LLMLingua-2</b></a> |
</p>

https://github.com/microsoft/LLMLingua/assets/30883354/eb0ea70d-6d4c-4aa7-8977-61f94bb87438

> **V-LLMinimum** là bản mở rộng tiếng Việt của họ LLMLingua (Microsoft, giấy phép MIT). Các điểm nâng cấp:
> - Chuẩn hoá Unicode (NFC) cho đầu vào, để dấu thanh và dấu mũ tiếng Việt không làm sai việc tách từ.
> - Tách câu theo quy tắc phù hợp tiếng Việt (dấu `. ! ? …` và xuống dòng), thay cho bộ punkt của nltk vốn huấn luyện cho tiếng Anh.
> - Khi chọn `language="vi"`, mô hình mặc định là LLMLingua-2 đa ngôn ngữ (XLM-RoBERTa) thay cho Llama-2 (chủ yếu tiếng Anh).
> - Nhận diện viết tắt tiếng Việt (TP., ThS., v.v.) để không tách câu nhầm.
> - Lọc từ đệm ("ừm", "ờm") tuỳ chọn.
> - **13 hồ sơ ngành nghề** với system prompt sẵn dùng (y khoa, dược, pháp lý, kế toán, phần mềm, giáo dục, marketing, báo chí, tài chính, nhân sự, nghiên cứu, xây dựng).
> - Giao diện dòng lệnh `v-llminimum`.
>
> Bản gốc tiếng Anh (LLMLingua) được giữ tại [README_en.md](./README_en.md). Các tên `<llmlingua>` trong cú pháp nén có cấu trúc là phần của thư viện gốc và được giữ nguyên.

## Tin tức
- 🍩 [24/12/13] Chúng tôi vừa phát hành công trình phân tích tập trung vào KV cache, [SCBench](https://aka.ms/SCBench), đánh giá các phương pháp ngữ cảnh dài dưới góc nhìn KV cache.
- 👘 [24/09/16] Chúng tôi vừa phát hành công trình offload KV cache, [RetrievalAttention](https://aka.ms/RetrievalAttention), giúp tăng tốc suy luận LLM ngữ cảnh dài bằng truy hồi vector.
- 🌀 [24/07/03] Chúng tôi vừa phát hành [MInference](https://aka.ms/MInference) để tăng tốc suy luận LLM ngữ cảnh dài, giảm độ trễ pre-filling tới **10 lần** trên A100 mà vẫn giữ độ chính xác với prompt **1M token**! Xem thêm [bài báo](https://arxiv.org/abs/2407.02490) và [trang dự án](https://aka.ms/MInference).
- 🧩 LLMLingua đã được tích hợp vào [Prompt flow](https://microsoft.github.io/promptflow/integrations/tools/llmlingua-prompt-compression-tool.html), một framework công cụ cho ứng dụng AI dựa trên LLM.
- 🦚 Chúng tôi vừa phát hành **LLMLingua-2**, nhanh hơn LLMLingua từ 3 đến 6 lần! Xem [bài báo](https://aclanthology.org/2024.findings-acl.57/), [trang dự án](https://llmlingua.com/llmlingua2.html) và [demo](https://huggingface.co/spaces/microsoft/LLMLingua-2).
- 👾 LLMLingua đã được tích hợp vào [LangChain](https://github.com/langchain-ai/langchain/blob/master/docs/docs/integrations/retrievers/llmlingua.ipynb) và [LlamaIndex](https://github.com/run-llama/llama_index/blob/main/docs/examples/node_postprocessor/LongLLMLingua.ipynb), hai framework RAG phổ biến.
- 🤳 Slide trình bày được chia sẻ tại [AI Time tháng 1/2024](https://drive.google.com/file/d/1fzK3wOvy2boF7XzaYuq2bQ3jFeP1WMk3/view?usp=sharing).
- 🖥 Slide EMNLP'23 có tại [Session 5](https://drive.google.com/file/d/1GxQLAEN8bBB2yiEdQdW4UKoJzZc0es9t/view) và [BoF-6](https://drive.google.com/file/d/1LJBUfJrKxbpdkwo13SgPOqugk-UjLVIF/view).
- 📚 Đọc [bài blog](https://medium.com/@iofu728/longllmlingua-bye-bye-to-middle-loss-and-save-on-your-rag-costs-via-prompt-compression-54b559b9ddf7) về lợi ích RAG và tiết kiệm chi phí nhờ nén prompt. Ví dụ mã nằm [tại đây](https://github.com/microsoft/LLMLingua/blob/main/examples/Retrieval.ipynb).
- 🎈 Truy cập [trang dự án](https://llmlingua.com/) để xem các ca áp dụng thực tế trong RAG, họp trực tuyến, CoT và code.
- 👨‍🦯 Khám phá thư mục [`./examples`](./examples) với các ví dụ: [LLMLingua-2](./examples/LLMLingua2.ipynb), [RAG](./examples/RAG.ipynb), [Họp trực tuyến](./examples/OnlineMeeting.ipynb), [CoT](./examples/CoT.ipynb), [Code](./examples/Code.ipynb) và [RAG với LlamaIndex](./examples/RAGLlamaIndex.ipynb).

## TL;DR

LLMLingua dùng một mô hình ngôn ngữ nhỏ nhưng đã được huấn luyện tốt (ví dụ GPT2-small, LLaMA-7B) để nhận diện và loại bỏ các token không cần thiết trong prompt. Cách này giúp suy luận với LLM hiệu quả hơn, đạt tỷ lệ nén lên tới 20 lần với mất mát hiệu năng tối thiểu.

- [LLMLingua: Compressing Prompts for Accelerated Inference of Large Language Models](https://aclanthology.org/2023.emnlp-main.825/) (EMNLP 2023)<br>
  _Huiqiang Jiang, Qianhui Wu, Chin-Yew Lin, Yuqing Yang và Lili Qiu_

LongLLMLingua giảm hiện tượng "lost in the middle" (mất thông tin ở giữa ngữ cảnh dài) của LLM, nâng cao khả năng xử lý thông tin ngữ cảnh dài. Nó giảm chi phí và tăng hiệu quả nhờ nén prompt, cải thiện hiệu năng RAG tới 21,4% chỉ với 1/4 số token.

- [LongLLMLingua: Accelerating and Enhancing LLMs in Long Context Scenarios via Prompt Compression](https://aclanthology.org/2024.acl-long.91/) (ACL 2024 và ICLR ME-FoMo 2024)<br>
  _Huiqiang Jiang, Qianhui Wu, Xufang Luo, Dongsheng Li, Chin-Yew Lin, Yuqing Yang và Lili Qiu_

LLMLingua-2 là phương pháp nén prompt nhỏ gọn nhưng mạnh, được huấn luyện bằng chưng cất dữ liệu từ GPT-4 để phân loại token với bộ mã hoá cỡ BERT. Nó nổi bật ở khả năng nén không phụ thuộc tác vụ, xử lý tốt dữ liệu ngoài miền huấn luyện, và nhanh hơn LLMLingua từ 3 đến 6 lần.

- [LLMLingua-2: Data Distillation for Efficient and Faithful Task-Agnostic Prompt Compression](https://aclanthology.org/2024.findings-acl.57/) (ACL 2024 Findings)<br>
  _Zhuoshi Pan, Qianhui Wu, Huiqiang Jiang, Menglin Xia, Xufang Luo, Jue Zhang, Qingwei Lin, Victor Ruhle, Yuqing Yang, Chin-Yew Lin, H. Vicky Zhao, Lili Qiu, Dongmei Zhang_

SecurityLingua là mô hình bảo vệ an toàn, dùng nén prompt nhận biết bảo mật để lộ ra ý đồ độc hại đằng sau các cuộc tấn công jailbreak, giúp LLM nhận diện tấn công và trả lời an toàn. Nhờ nén prompt rất hiệu quả, lớp bảo vệ này có chi phí không đáng kể và tốn ít hơn 100 lần chi phí token so với các phương pháp guardrail LLM hiện đại.

- [SecurityLingua: Efficient Defense of LLM Jailbreak Attacks via Security-Aware Prompt Compression](https://openreview.net/forum?id=tybbSo6wba) (CoLM 2025)<br>
  _Yucheng Li, Surin Ahn, Huiqiang Jiang, Amir H. Abdi, Yuqing Yang và Lili Qiu_

## 🎥 Tổng quan

![Bối cảnh](./images/LLMLingua_motivation.png)

- Bạn đã bao giờ gặp giới hạn token khi nhờ ChatGPT tóm tắt một văn bản dài chưa?
- Bạn có bực mình khi ChatGPT quên các chỉ dẫn trước đó sau khi tinh chỉnh quá nhiều?
- Bạn có từng tốn nhiều chi phí khi dùng API GPT-3.5/4 cho các thí nghiệm, dù kết quả rất tốt?

Các LLM như ChatGPT và GPT-4 rất giỏi khái quát hoá và suy luận, nhưng thường gặp khó khăn với giới hạn độ dài prompt và cách tính giá theo prompt.

![Động cơ của LLMLingua](./images/motivation.png)

Giờ bạn có thể dùng **LLMLingua**, **LongLLMLingua** và **LLMLingua-2**!

Các công cụ này nén prompt tới **20 lần**, giúp LLM hữu ích hơn.

- 💰 **Tiết kiệm chi phí**: Giảm cả độ dài prompt lẫn độ dài đầu ra với chi phí phụ rất nhỏ.
- 📝 **Hỗ trợ ngữ cảnh dài**: Tăng khả năng xử lý ngữ cảnh dài, giảm hiện tượng "lost in the middle" và cải thiện hiệu năng chung.
- ⚖️ **Bền vững**: Không cần huấn luyện thêm cho LLM.
- 🕵️ **Giữ lại thông tin**: Bảo toàn thông tin gốc của prompt như ICL và chuỗi suy luận.
- 📜 **Nén KV-Cache**: Tăng tốc quá trình suy luận.
- 🪃 **Khôi phục toàn diện**: GPT-4 có thể khôi phục đầy đủ thông tin quan trọng từ prompt đã nén.
- 🇻🇳 **Hỗ trợ tiếng Việt**: Chuẩn hoá Unicode, tách câu theo quy tắc tiếng Việt và mô hình đa ngôn ngữ mặc định khi chọn `language="vi"`.

![Khung của LLMLingua](./images/LLMLingua.png)

![Khung của LongLLMLingua](./images/LongLLMLingua.png)

![Khung của LLMLingua-2](./images/LLMLingua-2.png)

PS: Demo này dựa trên dự án [alt-gpt](https://github.com/feedox/alt-gpt). Cảm ơn đặc biệt @Livshitz vì những đóng góp quý giá.

Nếu repo này hữu ích cho bạn, hãy trích dẫn các bài báo sau:

```bibtex
@inproceedings{jiang-etal-2023-llmlingua,
    title = "{LLML}ingua: Compressing Prompts for Accelerated Inference of Large Language Models",
    author = "Huiqiang Jiang and Qianhui Wu and Chin-Yew Lin and Yuqing Yang and Lili Qiu",
    editor = "Bouamor, Houda  and
      Pino, Juan  and
      Bali, Kalika",
    booktitle = "Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing",
    month = dec,
    year = "2023",
    address = "Singapore",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2023.emnlp-main.825",
    doi = "10.18653/v1/2023.emnlp-main.825",
    pages = "13358--13376",
}
```

```bibtex
@inproceedings{jiang-etal-2024-longllmlingua,
    title = "{L}ong{LLML}ingua: Accelerating and Enhancing {LLM}s in Long Context Scenarios via Prompt Compression",
    author = "Huiqiang Jiang and Qianhui Wu and and Xufang Luo and Dongsheng Li and Chin-Yew Lin and Yuqing Yang and Lili Qiu",
    editor = "Ku, Lun-Wei  and
      Martins, Andre  and
      Srikumar, Vivek",
    booktitle = "Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)",
    month = aug,
    year = "2024",
    address = "Bangkok, Thailand",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2024.acl-long.91",
    pages = "1658--1677",
}
```

```bibtex
@inproceedings{pan-etal-2024-llmlingua,
    title = "{LLML}ingua-2: Data Distillation for Efficient and Faithful Task-Agnostic Prompt Compression",
    author = "Zhuoshi Pan and Qianhui Wu and Huiqiang Jiang and Menglin Xia and Xufang Luo and Jue Zhang and Qingwei Lin and Victor Ruhle and Yuqing Yang and Chin-Yew Lin and H. Vicky Zhao and Lili Qiu and Dongmei Zhang",
    editor = "Ku, Lun-Wei  and
      Martins, Andre  and
      Srikumar, Vivek",
    booktitle = "Findings of the Association for Computational Linguistics ACL 2024",
    month = aug,
    year = "2024",
    address = "Bangkok, Thailand and virtual meeting",
    publisher = "Association for Computational Linguistics",
    url = "https://aclanthology.org/2024.findings-acl.57",
    pages = "963--981",
}
```

```bibtex
@inproceedings{li2025securitylingua,
  title={{S}ecurity{L}ingua: Efficient Defense of {LLM} Jailbreak Attacks via Security-Aware Prompt Compression},
  author={Yucheng Li and Surin Ahn and Huiqiang Jiang and Amir H. Abdi and Yuqing Yang and Lili Qiu},
  booktitle={Second Conference on Language Modeling},
  year={2025},
  url={https://openreview.net/forum?id=tybbSo6wba}
}
```

## 🎯 Bắt đầu nhanh

#### 1. **Cài đặt V-LLMinimum:**

Cài đặt bằng pip:

```bash
pip install v-llminimum
```

Gói `llmlingua` vẫn được giữ để tương thích ngược, nên `from vllminimum import PromptCompressor` vẫn chạy.

#### 2. **Nén prompt với các phương pháp họ LLMLingua:**

Với **LLMLingua**, bạn có thể nén prompt dễ dàng:

```python
from vllminimum import PromptCompressor

llm_lingua = PromptCompressor()
compressed_prompt = llm_lingua.compress_prompt(prompt, instruction="", question="", target_token=200)

# Kết quả trả về là dict gồm: compressed_prompt, origin_tokens, compressed_tokens, ratio, saving

## Hoặc dùng mô hình phi-2
llm_lingua = PromptCompressor("microsoft/phi-2")

## Hoặc dùng mô hình lượng tử hoá, ví dụ TheBloke/Llama-2-7b-Chat-GPTQ, chỉ cần dưới 8GB bộ nhớ GPU.
## Trước đó, cần cài: pip install optimum auto-gptq
llm_lingua = PromptCompressor("TheBloke/Llama-2-7b-Chat-GPTQ", model_config={"revision": "main"})
```

#### 🇻🇳 Nén prompt tiếng Việt

Chỉ cần thêm `language="vi"`. Khi đó:
- Đầu vào được chuẩn hoá Unicode (NFC) trước khi xử lý.
- Câu được tách bằng bộ tách câu hỗ trợ dấu câu và viết tắt tiếng Việt.
- Nếu bạn không chỉ định `model_name`, mô hình mặc định là `microsoft/llmlingua-2-xlm-roberta-large-meetingbank` (LLMLingua-2 dùng XLM-RoBERTa, bao phủ tiếng Việt).

```python
from vllminimum import PromptCompressor

llm_lingua = PromptCompressor(language="vi")

prompt_vi = """Bệnh nhân nam 45 tuổi, nhập viện vì đau ngực kéo dài hai giờ. Huyết áp 150/95 mmHg.
Tiền sử tăng huyết áp và hút thuốc lá mười năm. Bác sĩ chỉ định làm điện tâm đồ và xét nghiệm troponin."""

result = llm_lingua.compress_prompt(prompt_vi, rate=0.5)
print(result["compressed_prompt"])
```

Mẹo khi dùng với tiếng Việt:
- Nếu máy cấu hình yếu, dùng mô hình nhẹ hơn: `model_name="microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank"`. Mô hình này cũng đa ngôn ngữ, bao gồm tiếng Việt, và nhỏ hơn đáng kể.
- Dùng `force_tokens=["\n", "?", "!", ":"]` để giữ các dấu câu có vai trò cấu trúc.
- Bộ tách câu đã nhận diện các viết tắt phổ biến (TP., TS., ThS., BS., v.v.). Nếu văn bản của bạn có viết tắt khác, thêm vào `_ABBREVIATIONS` trong `vllminimum/vietnamese.py`.

Lưu ý quan trọng: các mô hình LLMLingua-2 hiện có được huấn luyện chủ yếu trên dữ liệu tiếng Anh (MeetingBank). Việc dùng cho tiếng Việt là zero-shot, tức chưa được đánh giá chính thức trên dữ liệu tiếng Việt. Hãy đo chất lượng trên tác vụ thực của bạn trước khi triển khai.

Để dùng **LongLLMLingua** cho các kịch bản của bạn:

```python
from vllminimum import PromptCompressor

llm_lingua = PromptCompressor()
compressed_prompt = llm_lingua.compress_prompt(
    prompt_list,
    question=question,
    rate=0.55,
    # Tham số riêng của LongLLMLingua
    condition_in_question="after_condition",
    reorder_context="sort",
    dynamic_context_compression_ratio=0.3, # hoặc 0.4
    condition_compare=True,
    context_budget="+100",
    rank_method="longllmlingua",
)
```

Để dùng **LLMLingua-2** cho các kịch bản của bạn:

```python
from vllminimum import PromptCompressor

llm_lingua = PromptCompressor(
    model_name="microsoft/llmlingua-2-xlm-roberta-large-meetingbank",
    use_llmlingua2=True, # Bật chế độ LLMLingua-2
)
compressed_prompt = llm_lingua.compress_prompt(prompt, rate=0.33, force_tokens=['\n', '?'])

## Hoặc dùng bản LLMLingua-2 nhỏ hơn
llm_lingua = PromptCompressor(
    model_name="microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank",
    use_llmlingua2=True, # Bật chế độ LLMLingua-2
)
```

Để dùng **SecurityLingua** cho các kịch bản của bạn:

```python
from vllminimum import PromptCompressor

securitylingua = PromptCompressor(
    model_name="SecurityLingua/securitylingua-xlm-s2s",
    use_slingua=True
)
intention = securitylingua.compress_prompt(malicious_prompt)
```

Chi tiết về SecurityLingua xem tại [readme của securitylingua](./experiments/securitylingua/readme.md).

#### 🧑‍⚕️ Hồ sơ ngành nghề (system prompt sẵn dùng)

Mỗi ngành có một hồ sơ gồm system prompt tiếng Việt, tỷ lệ nén mặc định và các token cấu trúc cần giữ lại. System prompt **không bị nén**; chỉ ngữ cảnh được nén.

| Khoá | Ngành | Khoá | Ngành |
|---|---|---|---|
| `y_khoa` | Y khoa | `marketing` | Marketing |
| `duoc` | Dược | `bao_chi` | Báo chí |
| `luat` | Pháp lý | `tai_chinh` | Tài chính - Ngân hàng |
| `ke_toan` | Kế toán - Kiểm toán | `nhan_su` | Nhân sự |
| `phan_mem` | Phần mềm | `nghien_cuu` | Nghiên cứu khoa học |
| `giao_duc` | Giáo dục | `xay_dung` | Xây dựng |

```python
from vllminimum import PromptCompressor
from vllminimum.profiles import get_profile, compress_for_profile

compressor = PromptCompressor(language="vi")
profile = get_profile("y_khoa")

result = compress_for_profile(compressor, van_ban, profile, question="Chỉ định xét nghiệm nào?")
messages = result["messages"]   # [system, user], sẵn sàng gửi tới API chat
```

#### 💻 Dòng lệnh

```bash
v-llminimum --list-profiles
v-llminimum ban_ghi.txt --profile y_khoa --rate 0.5 -o ket_qua.txt
cat tai_lieu.txt | v-llminimum --lang vi --remove-fillers --json
```

Lưu ý: system prompt của các hồ sơ là điểm khởi đầu. Hãy điều chỉnh cho đúng quy trình và quy định của tổ chức bạn trước khi dùng trong sản phẩm thật, đặc biệt với các ngành y khoa, dược, pháp lý và tài chính.

#### 3. **Nâng cao - Nén prompt có cấu trúc:**

Chia văn bản thành các phần, quyết định có nén hay không và tỷ lệ nén cho từng phần. Dùng thẻ `<llmlingua></llmlingua>` để phân đoạn ngữ cảnh, với các tham số tuỳ chọn `rate` và `compress`.

> Lưu ý: nén có cấu trúc chạy theo chế độ LLMLingua-1 và cần một mô hình ngôn ngữ nhân quả (causal LM), không dùng được với mô hình LLMLingua-2. Vì vậy ví dụ dưới đây khởi tạo bộ nén riêng, không tái sử dụng bộ nén LLMLingua-2 ở trên. Có thể thay `Qwen/Qwen2.5-0.5B` bằng mô hình khác mà bạn có.

```python
llm_lingua_struct = PromptCompressor("Qwen/Qwen2.5-0.5B", language="vi")

structured_prompt = """<llmlingua, compress=False>Người nói 4:</llmlingua><llmlingua, rate=0.4> Cảm ơn. Chúng ta có thể bàn về các nội dung chức năng không? Tôi nghĩ các mục là 11, 3, 14, 16 và 28.</llmlingua><llmlingua, compress=False>
Người nói 0:</llmlingua><llmlingua, rate=0.4> Mục 11 là đề xuất của Hội đồng về tăng ngân sách quỹ chung của Sở Thị trưởng thêm 200 đô la để hỗ trợ thư viện công cộng địa phương. Mục 12 là đề xuất tăng ngân sách quỹ quảng bá lễ hội cuối hè thêm 10.000 đô la.</llmlingua><llmlingua, compress=False>
Người nói 4:</llmlingua><llmlingua, rate=0.6> Chúng ta có một chương trình khuyến mãi và cần ý kiến của mọi người.</llmlingua>"""
compressed_prompt = llm_lingua_struct.structured_compress_prompt(structured_prompt, instruction="", question="", rate=0.5)
print(compressed_prompt['compressed_prompt'])
```

#### 4. **Tìm hiểu thêm:**

Để hiểu cách áp dụng LLMLingua và LongLLMLingua trong thực tế như RAG, họp trực tuyến, CoT và code, xem [**các ví dụ**](./examples). Hướng dẫn chi tiết có trong [**tài liệu**](./DOCUMENT.md).

#### 5. **Thu thập dữ liệu và huấn luyện LLMLingua-2:**

Để huấn luyện bộ nén trên dữ liệu riêng, xem [**data_collection**](./experiments/llmlingua2/data_collection) và [**model_training**](./experiments/llmlingua2/model_training).

## Câu hỏi thường gặp

Xem thêm tại [mục FAQ](./Transparency_FAQ.md).

## Đóng góp

Dự án hoan nghênh các đóng góp và đề xuất. Hầu hết đóng góp yêu cầu bạn đồng ý với Thoả thuận cấp phép đóng góp (CLA), xác nhận bạn có quyền và thực sự cấp quyền sử dụng đóng góp đó cho chúng tôi. Chi tiết tại https://cla.opensource.microsoft.com.

Khi bạn gửi pull request, bot CLA sẽ tự động kiểm tra bạn có cần cung cấp CLA hay không và ghi chú trên PR (ví dụ: trạng thái kiểm tra, bình luận). Chỉ cần làm theo hướng dẫn của bot. Bạn chỉ cần làm việc này một lần cho tất cả các repo dùng CLA của chúng tôi.

Dự án này áp dụng [Quy tắc ứng xử mã nguồn mở của Microsoft](https://opensource.microsoft.com/codeofconduct/). Xem thêm tại [FAQ về Quy tắc ứng xử](https://opensource.microsoft.com/codeofconduct/faq/) hoặc liên hệ [opencode@microsoft.com](mailto:opencode@microsoft.com) nếu có câu hỏi hay bình luận.

## Nhãn hiệu

Dự án này có thể chứa nhãn hiệu hoặc logo của các dự án, sản phẩm hay dịch vụ. Việc sử dụng nhãn hiệu hoặc logo của Microsoft phải tuân theo [Hướng dẫn sử dụng nhãn hiệu & thương hiệu của Microsoft](https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/general). Việc dùng nhãn hiệu Microsoft trong phiên bản sửa đổi của dự án không được gây nhầm lẫn hoặc ngụ ý Microsoft tài trợ. Mọi việc dùng nhãn hiệu của bên thứ ba phải tuân theo chính sách của bên đó.
#   V - L L M i n i m u m  
 