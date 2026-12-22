# Copyright (c) 2023-2025 Microsoft
# Licensed under The MIT License [see LICENSE for details]

import unittest

from vllminimum.profiles import (
    PROFILES,
    build_messages,
    compress_for_profile,
    get_profile,
    list_categories,
    list_occupations,
    list_profiles,
)


class _FakeCompressor:
    """Compressor giả để kiểm thử luồng nén mà không tải mô hình."""

    def __init__(self, use_llmlingua2=False):
        self.use_llmlingua2 = use_llmlingua2
        self.calls = []

    def compress_prompt(self, text, **kwargs):
        self.calls.append(kwargs)
        return {"compressed_prompt": text[:10], "origin_tokens": 100,
                "compressed_tokens": 10, "ratio": "10x"}


class ProfileTester(unittest.TestCase):

    def test_twelve_plus_profiles_with_unique_keys(self):
        profiles = list_profiles()
        self.assertGreaterEqual(len(profiles), 12)
        self.assertEqual(len({p.key for p in profiles}), len(profiles))

    def test_every_profile_has_usable_system_prompt(self):
        for p in list_profiles():
            with self.subTest(profile=p.key):
                self.assertTrue(p.name)
                self.assertGreater(len(p.system_prompt), 80)
                self.assertTrue(0 < p.rate <= 1.0)

    def test_medical_profile_warns_about_clinical_decisions(self):
        prompt = get_profile("y_khoa").system_prompt
        self.assertIn("bác sĩ", prompt)

    def test_unknown_profile_lists_valid_keys(self):
        with self.assertRaises(KeyError) as ctx:
            get_profile("khong_co")
        self.assertIn("--list-profiles", str(ctx.exception))

    def test_build_messages_keeps_system_prompt_separate(self):
        p = get_profile("phan_mem")
        msgs = build_messages(p, "ngữ cảnh", "Lỗi này là gì?")
        self.assertEqual(msgs[0], {"role": "system", "content": p.system_prompt})
        self.assertIn("Câu hỏi: Lỗi này là gì?", msgs[1]["content"])

    def test_compress_for_profile_uses_profile_rate_and_attaches_messages(self):
        comp = _FakeCompressor(use_llmlingua2=False)
        result = compress_for_profile(comp, "Một đoạn văn bản dài để nén.", get_profile("ke_toan"))
        self.assertEqual(comp.calls[0]["rate"], get_profile("ke_toan").rate)
        self.assertNotIn("force_tokens", comp.calls[0])  # LLMLingua-1 không nhận tham số này
        self.assertEqual(result["messages"][0]["role"], "system")

    def test_force_tokens_only_passed_to_llmlingua2(self):
        comp = _FakeCompressor(use_llmlingua2=True)
        compress_for_profile(comp, "văn bản", get_profile("y_khoa"), rate=0.3)
        self.assertEqual(comp.calls[0]["rate"], 0.3)
        self.assertIn("force_tokens", comp.calls[0])

    def test_profiles_registry_matches_list(self):
        self.assertEqual(set(PROFILES), {p.key for p in list_profiles()})


class CatalogTester(unittest.TestCase):

    def test_catalog_has_342_occupations(self):
        self.assertEqual(len(list_occupations()), 342)

    def test_catalog_profile_has_prompt_and_metadata(self):
        p = get_profile("physicians-and-surgeons")
        self.assertEqual(p.source, "catalog")
        self.assertIn("Physicians and surgeons", p.system_prompt)
        self.assertIn("Trả lời bằng tiếng Việt", p.system_prompt)
        self.assertIsNotNone(p.ai_exposure)
        self.assertTrue(0 <= p.ai_exposure <= 10)

    def test_curated_profiles_still_marked_curated(self):
        self.assertEqual(get_profile("y_khoa").source, "curated")

    def test_filter_by_vietnamese_and_english_category(self):
        vi = list_occupations(category="Y tế")
        en = list_occupations(category="healthcare")
        self.assertEqual(len(vi), len(en))
        self.assertGreater(len(vi), 0)
        self.assertTrue(all(p.category == "healthcare" for p in vi))

    def test_search_matches_name_or_description(self):
        hits = list_occupations(query="teacher")
        self.assertTrue(any("teacher" in p.name.lower() for p in hits))

    def test_every_category_has_vietnamese_name(self):
        for key, name in list_categories():
            with self.subTest(category=key):
                self.assertNotEqual(key, name)

    def test_unknown_key_mentions_catalog(self):
        with self.assertRaises(KeyError) as ctx:
            get_profile("khong-co-nghe-nay")
        self.assertIn("--list-occupations", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
