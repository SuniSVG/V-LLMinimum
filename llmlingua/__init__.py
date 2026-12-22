# Copyright (c) 2023-2025 Microsoft
# Licensed under The MIT License [see LICENSE for details]
#
# Gói tương thích ngược: `import llmlingua` vẫn hoạt động.
# Gói chính của V-LLMinimum là `vllminimum`.

from vllminimum import PromptCompressor
from vllminimum.version import VERSION as __version__

__all__ = ["PromptCompressor"]
