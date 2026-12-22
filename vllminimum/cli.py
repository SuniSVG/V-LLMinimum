# Copyright (c) 2023-2025 Microsoft
# Licensed under The MIT License [see LICENSE for details]
#
# Giao diện dòng lệnh: v-llminimum
#   v-llminimum --list-profiles
#   v-llminimum van_ban.txt --profile y_khoa --rate 0.5 -o ket_qua.txt
#   cat prompt.txt | v-llminimum --lang vi --remove-fillers --json

import argparse
import json
import sys

from .profiles import (
    compress_for_profile,
    get_profile,
    list_categories,
    list_occupations,
    list_profiles,
)
from .vietnamese import SUPPORTED_LANGUAGES, normalize_text, remove_fillers


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="v-llminimum",
        description="Nén prompt tiếng Việt cho LLM, có hồ sơ ngành nghề sẵn dùng.",
    )
    parser.add_argument(
        "input", nargs="?", default="-",
        help="File văn bản cần nén. Dùng '-' hoặc bỏ trống để đọc từ stdin.",
    )
    parser.add_argument("--profile", help="Khoá hồ sơ, ví dụ y_khoa hoặc physicians-and-surgeons (xem --list-profiles, --list-occupations)")
    parser.add_argument("--list-profiles", action="store_true", help="Liệt kê 12 hồ sơ viết tay và thoát")
    parser.add_argument("--list-occupations", action="store_true", help="Liệt kê 342 nghề trong danh mục BLS và thoát")
    parser.add_argument("--list-categories", action="store_true", help="Liệt kê các nhóm nghề và thoát")
    parser.add_argument("--category", default=None, help="Lọc danh mục theo nhóm, ví dụ 'Y tế' hoặc 'healthcare'")
    parser.add_argument("--search", default=None, help="Tìm nghề theo từ khoá trong tên hoặc mô tả")
    parser.add_argument("--question", default=None, help="Câu hỏi đi kèm ngữ cảnh (tuỳ chọn)")
    parser.add_argument("--lang", choices=SUPPORTED_LANGUAGES, default="vi", help="Ngôn ngữ văn bản (mặc định: vi)")
    parser.add_argument("--rate", type=float, default=None, help="Tỷ lệ nén, ví dụ 0.5. Mặc định theo hồ sơ.")
    parser.add_argument("--target-token", type=float, default=-1, help="Số token mục tiêu sau khi nén")
    parser.add_argument("--model", default=None, help="Tên mô hình. Mặc định theo ngôn ngữ.")
    parser.add_argument("--device", default=None, help="Thiết bị, ví dụ cuda, cpu, mps")
    parser.add_argument("--remove-fillers", action="store_true", help="Bỏ từ đệm như 'ừm', 'ờm' trước khi nén")
    parser.add_argument("--json", action="store_true", help="In JSON gồm messages và thống kê")
    parser.add_argument("-o", "--output", default=None, help="Ghi kết quả ra file thay vì in ra màn hình")
    return parser


def _read_input(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def main(argv=None) -> int:
    args = _build_parser().parse_args(argv)

    if args.list_profiles:
        for profile in list_profiles():
            print(f"{profile.key}\t{profile.name}\t{profile.description}")
        return 0

    if args.list_categories:
        for key, name in list_categories():
            print(f"{key}\t{name}")
        return 0

    if args.list_occupations:
        for occ in list_occupations(category=args.category, query=args.search):
            exposure = "-" if occ.ai_exposure is None else str(occ.ai_exposure)
            print(f"{occ.key}\t{occ.name}\t[{occ.category}]\tAI={exposure}")
        return 0

    profile = None
    if args.profile:
        try:
            profile = get_profile(args.profile)
        except KeyError as exc:
            print(f"Lỗi: {exc.args[0]}", file=sys.stderr)
            return 2

    text = normalize_text(_read_input(args.input))
    if args.remove_fillers and args.lang == "vi":
        text = remove_fillers(text)

    # Nhập muộn: các lệnh --list-profiles và kiểm tra hồ sơ không cần torch.
    from .prompt_compressor import PromptCompressor

    compressor_kwargs = {"language": args.lang}
    if args.model:
        compressor_kwargs["model_name"] = args.model
    if args.device:
        compressor_kwargs["device_map"] = args.device
    compressor = PromptCompressor(**compressor_kwargs)

    if profile is not None:
        result = compress_for_profile(
            compressor, text, profile,
            rate=args.rate, target_token=args.target_token, question=args.question,
        )
    else:
        rate = 0.5 if args.rate is None else args.rate
        result = dict(compressor.compress_prompt(text, rate=rate, target_token=args.target_token))

    if args.json:
        payload = {
            "profile": profile.key if profile else None,
            "compressed_prompt": result["compressed_prompt"],
            "messages": result.get("messages"),
            "stats": {
                "origin_tokens": result.get("origin_tokens"),
                "compressed_tokens": result.get("compressed_tokens"),
                "ratio": result.get("ratio"),
            },
        }
        output = json.dumps(payload, ensure_ascii=False, indent=2)
    else:
        output = result["compressed_prompt"]

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
    else:
        print(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
