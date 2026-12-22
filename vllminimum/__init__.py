# Copyright (c) 2023-2025 Microsoft
# Licensed under The MIT License [see LICENSE for details]
#
# V-LLMinimum: nén prompt tiếng Việt, dựa trên họ LLMLingua (MIT).

from .version import VERSION as __version__

__all__ = ["PromptCompressor", "__version__"]


def __getattr__(name):
    # Import lazy: các module thuần (vietnamese, profiles, cli) dùng được
    # mà không cần torch/transformers.
    if name == "PromptCompressor":
        from .prompt_compressor import PromptCompressor

        return PromptCompressor
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
