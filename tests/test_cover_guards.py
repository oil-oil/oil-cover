import copy
import importlib.util
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("oil_cover", ROOT / "scripts/generate_oil_cover.py")
COVER = importlib.util.module_from_spec(SPEC)
with tempfile.TemporaryDirectory() as directory:
    config = Path(directory) / "config.json"
    config.write_text("{}", encoding="utf-8")
    with patch.dict(os.environ, {"OIL_COVER_CONFIG": str(config), "OIL_COVER_SKILL_DIR": str(ROOT)}):
        SPEC.loader.exec_module(COVER)


class CoverGuardTests(unittest.TestCase):
    def test_model_defaults_and_override_reach_analysis_prompt(self):
        with patch.object(sys, "argv", ["generate_oil_cover.py", "--image", "source.png"]):
            args = COVER.parse_args()
        self.assertEqual(args.analysis_model, "google/gemini-3.8-flash")
        self.assertEqual(args.image_model, "openai/gpt-image-2.5-flare")
        args.image_model = "test/custom-image-model"
        messages = COVER.build_analysis_messages(args, [], [], None, "", "")
        self.assertIn("Zenmux test/custom-image-model", messages[0]["content"])
        self.assertIn("20%-26%", messages[0]["content"])
        self.assertIn("NO pill capsule", messages[0]["content"])
        self.assertIn("tell test/custom-image-model", messages[1]["content"][0]["text"])
        self.assertNotIn("openai/gpt-image-2.", messages[0]["content"])

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.work = Path(self.temporary.name)

    def run_pipeline(self, title="未知产品体验", topic="", subtitle="Codex 实操", extra=(), prompt=None):
        transcript = self.work / "transcript.txt"
        transcript.write_text(subtitle, encoding="utf-8")
        argv = [
            "generate_oil_cover.py", "--image", str(ROOT / "assets/product-logos/codex-openai.png"),
            "--title", title, "--topic", topic, "--subtitle", str(transcript),
            "--output-root", str(self.work), "--dry-run", "--no-default-creator-portrait",
            "--api-key-file", str(self.work / "missing-key"), *extra,
        ]
        model_result = {
            "selected_frame": {"label": "input_01"},
            "title": {"main": "错误旧标题", "line_breaks": ["错误", "旧标题"]},
            "logo_plan": {"outside_logo_or_mark": "错误品牌"},
            "prompts": {
                aspect: {"prompt": prompt if prompt is not None else
                         'Title text: "错误旧标题" with exact line breaks "错误\\n旧标题"; optional subtitle "演示".'}
                for aspect in ("3x4", "4x3", "16x9")
            },
        }
        output = io.StringIO()
        with patch.object(sys, "argv", argv), patch.dict(os.environ, {"ZENMUX_API_KEY": ""}), \
                patch.object(COVER, "run_analysis", return_value=copy.deepcopy(model_result)) as analysis_call, \
                patch.object(COVER, "post_json", side_effect=AssertionError("不允许网络调用")), \
                patch.object(COVER, "generate_images", side_effect=AssertionError("不允许生图调用")), \
                redirect_stdout(output):
            COVER.main()
        self.last_analysis_messages = analysis_call.call_args.args[2]
        manifest = json.loads(output.getvalue())
        analysis = json.loads(Path(manifest["analysis_path"]).read_text(encoding="utf-8"))
        return manifest, analysis

    def test_secret_command_argument_is_rejected_without_echo(self):
        with self.assertRaises(ValueError) as error:
            self.run_pipeline(extra=("--api-key", "fake-test-secret"))
        self.assertNotIn("fake-test-secret", str(error.exception))

    def test_unknown_title_does_not_take_a_brand_from_subtitles(self):
        manifest, analysis = self.run_pipeline()
        self.assertEqual(manifest["logos"], [])
        self.assertEqual(analysis["logo_plan"]["outside_logo_or_mark"], "")
        for prompt in analysis["prompts"].values():
            self.assertIn("no verified product logo reference", prompt["prompt"])

    def test_title_brand_wins_over_topic_and_subtitles(self):
        manifest, _ = self.run_pipeline(title="Grok 实操", topic="Codex 辅助开发")
        self.assertEqual([item["label"] for item in manifest["logos"]], ["logo_01_grok"])

    def test_nano_banana_brand_matches_nano_banana_logo(self):
        for title in ("Nano Banana 3 实测", "Nano Banana 多图层玩法"):
            with self.subTest(title=title):
                manifest, _ = self.run_pipeline(title=title, topic="Gemini 生图对比")
                self.assertEqual([item["label"] for item in manifest["logos"]], ["logo_01_nano-banana"])

    def test_analysis_prompt_forbids_fake_checklist_cards(self):
        with patch.object(sys, "argv", ["generate_oil_cover.py", "--image", "source.png"]):
            args = COVER.parse_args()
        messages = COVER.build_analysis_messages(args, [], [], None, "", "")
        self.assertIn("fake white macOS checklist", messages[0]["content"])
        self.assertIn("low-saturation harmonious color", messages[0]["content"])

    def test_no_logo_prompt_avoids_logo_lockup_conflict_and_switches_when_logo_supplied(self):
        with patch.object(sys, "argv", ["generate_oil_cover.py", "--image", "source.png"]):
            args = COVER.parse_args()
        no_logo_msgs = COVER.build_analysis_messages(args, [], [], None, "", "")
        system_no_logo = no_logo_msgs[0]["content"]
        user_no_logo = no_logo_msgs[1]["content"][0]["text"]
        self.assertIn("text-only refined brand wordmark", system_no_logo)
        self.assertIn("STRICTLY NO icon", system_no_logo)
        self.assertNotIn("logo lockup", system_no_logo.lower())
        self.assertIn("text-only refined brand wordmark", user_no_logo)
        self.assertNotIn("small product logo + brand name", user_no_logo.lower())

        logo_ref = [{"label": "logo_01_oil-ui", "path": str(ROOT / "assets/product-logos/oil-ui.png")}]
        with_logo_msgs = COVER.build_analysis_messages(args, [], logo_ref, None, "", "")
        self.assertIn("verified supplied product logo image", with_logo_msgs[0]["content"])
        self.assertIn("verified product logo", with_logo_msgs[1]["content"][0]["text"])

    def test_analysis_prompt_requires_direct_plain_cover_copy(self):
        with patch.object(sys, "argv", ["generate_oil_cover.py", "--image", "source.png"]):
            args = COVER.parse_args()
        messages = COVER.build_analysis_messages(args, [], [], None, "", "")
        user_text = messages[1]["content"][0]["text"]
        self.assertIn("direct and plain-spoken", user_text)
        self.assertIn("subtitle never rescues a vague main title", user_text)
        self.assertIn("direct and plain-spoken", messages[0]["content"] if "direct and plain-spoken" in messages[0]["content"] else user_text)
        for banned in ("真实项目实测", "全流程实战"):
            self.assertIn(banned, user_text)
        # Direct-first principle present in all three docs, no suspense backdoor.
        for name in ("SKILL.md", "references/cover-rules.md", "references/agent-native-flow.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn("第一原则：直白", text if "第一原则" in text else (ROOT / name).read_text(encoding="utf-8")) if name != "references/agent-native-flow.md" else self.assertIn("直白第一", text)
            self.assertNotIn("副标题必须同时点明", text)

    def test_analysis_prompt_enforces_gallery_abstract_mist_and_pure_black_headline_rules(self):
        with patch.object(sys, "argv", ["generate_oil_cover.py", "--image", "source.png"]):
            args = COVER.parse_args()
        messages = COVER.build_analysis_messages(args, [], [], None, "", "")
        system_text = messages[0]["content"]
        user_text = messages[1]["content"][0]["text"]
        for bad_trigger in ("twilight slate", "warm pale gold", "strictly NO Songti", "Editorial Accent Ink"):
            self.assertNotIn(bad_trigger, system_text)
            self.assertNotIn(bad_trigger, user_text)
        for required_cue in (
            "fine-art gallery paper grain",
            "abstract watercolor/pigment mist washes",
            "ZERO mountains",
            "ZERO pine trees",
            "ZERO branches/leaves/foliage",
            "ZERO generic SaaS radial gradient orbs",
            "ZERO circular purple/orange/blue glow blobs",
            "STRICTLY NO colored headline text",
            "ZERO blue text",
            "20%-26%",
            "Editorial Marker Wash",
            "Editorial Key-Insight",
        ):
            self.assertIn(required_cue, system_text)
        self.assertIn("STRICTLY NO colored headline text", user_text)
        self.assertIn("Editorial Marker Wash ONLY", user_text)

    def test_pure_black_headline_and_gallery_mist_backfill_is_idempotent(self):
        manifest, analysis = self.run_pipeline(
            title="AI写网页 少点AI味",
            prompt='Title text: "AI写网页 少点AI味". Use bold editorial Chinese display serif on a light background with grid.',
        )
        for item in analysis["prompts"].values():
            text = item["prompt"]
            self.assertIn("STRICTLY NO colored headline text", text)
            self.assertIn("ZERO mountains", text)
            self.assertIn("ZERO generic SaaS radial gradient orbs", text)
            self.assertIn("Screen cleanup guard:", text)
            self.assertNotIn("Editorial Accent Ink", text)
        before = copy.deepcopy(analysis["prompts"])
        args = type("Args", (), {"title": "AI写网页 少点AI味", "default_creator_portrait": False, "allow_subtitle": True})()
        COVER.apply_script_guards(args, analysis, Path(manifest["analysis_path"]).parent, [])
        self.assertEqual(analysis["prompts"], before)

    def test_frame_selection_decouples_visual_gallery_priority_from_url_and_price_cleanup(self):
        with patch.object(sys, "argv", ["generate_oil_cover.py", "--image", "source.png"]):
            args = COVER.parse_args()
        messages = COVER.build_analysis_messages(args, [], [], None, "", "")
        system_text = messages[0]["content"]
        user_text = messages[1]["content"][0]["text"]
        self.assertIn("prioritize high-impact multi-card visual showcase galleries", system_text)
        self.assertIn("NEVER downgrade from the visually strongest gallery or full-workspace frame", system_text)
        self.assertIn("Decouple frame selection from text cleanup", user_text)
        self.assertIn("NEVER reject or downgrade from the visually strongest gallery or full-workspace frame", user_text)
        self.assertNotIn("Actively AVOID frames showing pricing/membership tables", user_text)
        self.assertNotIn("without pricing tables", system_text)
        self.assertNotIn("without pricing grids", user_text)

        rules_text = (ROOT / "references/cover-rules.md").read_text(encoding="utf-8")
        self.assertIn("选帧与清洗解耦", rules_text)
        self.assertIn("严禁因地址栏网址或角落小号定价字样降级选帧", rules_text)
        self.assertNotIn("不要为了凑多卡片而选带价格表的首页", rules_text)
        self.assertNotIn("严禁优先挑选含会员定价数字", rules_text)

    def test_no_logo_guard_replaces_accidental_logo_lockup_idempotently(self):
        manifest, analysis = self.run_pipeline(
            title="多Agent协作 从0到1上手",
            prompt='Title text: "多Agent协作 从0到1上手". Top-left features small independent Orca logo lockup.',
        )
        for item in analysis["prompts"].values():
            self.assertNotIn("logo lockup", item["prompt"].lower())
            self.assertIn("text-only wordmark (no icon)", item["prompt"])
        before = copy.deepcopy(analysis["prompts"])
        args = type("Args", (), {"title": "多Agent协作 从0到1上手", "default_creator_portrait": False, "allow_subtitle": True})()
        COVER.apply_script_guards(args, analysis, Path(manifest["analysis_path"]).parent, [])
        self.assertEqual(analysis["prompts"], before)

    def test_missing_primary_asset_does_not_select_the_topic_brand(self):
        logo_dir = self.work / "logos"
        logo_dir.mkdir()
        (logo_dir / "codex-openai.png").write_bytes((ROOT / "assets/product-logos/codex-openai.png").read_bytes())
        with patch.object(COVER, "PRODUCT_LOGO_DIR", logo_dir):
            manifest, _ = self.run_pipeline(title="Grok 实操", topic="Codex 辅助开发")
        self.assertEqual(manifest["logos"], [])

    def test_topic_can_supply_a_logo_without_a_title(self):
        manifest, _ = self.run_pipeline(title="", topic="飞书 CLI")
        self.assertEqual([item["label"] for item in manifest["logos"]], ["logo_01_feishu"])

    def test_subtitle_fallback_requires_no_title_or_topic(self):
        manifest, _ = self.run_pipeline(title="", topic="")
        self.assertEqual([item["label"] for item in manifest["logos"]], ["logo_01_codex-openai"])

    def test_explicit_logo_disables_automatic_selection(self):
        asset = ROOT / "assets/product-logos/deepseek.png"
        manifest, _ = self.run_pipeline(title="Codex 对比", extra=("--logo", str(asset)))
        self.assertEqual([item["label"] for item in manifest["logos"]], ["logo_01_deepseek"])

    def test_locked_title_reaches_every_written_sidecar(self):
        title = 'GPT-5.6 与 oil-html："A" 和 B\'s'
        manifest, analysis = self.run_pipeline(title=title)
        self.assertEqual(analysis["title"]["main"], title)
        self.assertEqual(len(manifest["prompt_sidecars"]), 3)
        for path in manifest["prompt_sidecars"].values():
            text = Path(path).read_text(encoding="utf-8")
            self.assertIn(json.dumps(title, ensure_ascii=False), text)
            self.assertNotIn("错误旧标题", text)
            self.assertNotIn("错误\\n旧标题", text)

    def test_prompt_without_title_field_gets_explicit_title(self):
        manifest, _ = self.run_pipeline(title="确定标题", prompt="Create a clean cover.")
        for path in manifest["prompt_sidecars"].values():
            self.assertIn('Title text: "确定标题"', Path(path).read_text(encoding="utf-8"))

    def test_chained_model_title_lines_do_not_survive_title_lock(self):
        prompt = (
            'Title text: "我的第一个付费 Skill" with exact line breaks "我的第一个付费 Skill" '
            'and "上线复盘" with exact line breaks. Highlight the words "付费 Skill"; '
            'optional short subtitle "69 元买断".'
        )
        manifest, _ = self.run_pipeline(title="我的第一个付费 Skill 上线复盘", prompt=prompt)
        for path in manifest["prompt_sidecars"].values():
            text = Path(path).read_text(encoding="utf-8")
            self.assertNotIn('and "上线复盘" with exact line breaks', text)
            self.assertEqual(text.count("Title text:"), 1)
            self.assertEqual(text.count("with exact line breaks"), 1)
            self.assertIn('optional short subtitle "69 元买断"', text)
            self.assertIn("Apply highlights to existing title glyphs", text)

    def test_short_or_latin_titles_are_not_split_inside_the_word(self):
        for title in ("好", "Codex", "GPT-5.6"):
            with self.subTest(title=title):
                _, analysis = self.run_pipeline(title=title)
                self.assertEqual(analysis["title"]["line_breaks"], [title])

    def test_model_line_breaks_preserve_the_exact_title_and_whole_identifiers(self):
        title = "开源一个Git可视化小工具"
        self.assertEqual(COVER.exact_title_lines(title, ["开源一个", "Git可视化小工具"]),
                         ["开源一个", "Git可视化小工具"])
        self.assertEqual(COVER.exact_title_lines("Git 可视化", ["Git", "可视化"]),
                         ["Git", "可视化"])
        for lines in (["开源一个", "Git可视化小工具", "Git可视化小工具"],
                      ["开源一个Gi", "t可视化小工具"]):
            self.assertEqual(COVER.exact_title_lines(title, lines), [title])
        self.assertEqual(COVER.exact_title_lines("GPT-5.6", ["GPT-", "5.6"]), ["GPT-5.6"])

    def test_numbered_title_lines_are_replaced_as_one_clause(self):
        title = "开源一个Git可视化小工具"
        analysis = {
            "title": {"main": title, "line_breaks": ["开源一个", "Git可视化小工具"]},
            "prompts": {aspect: {"prompt":
                'Title text: "开源一个" on line 1, "Git可视化小工具" on line 2, '
                'with a smaller subtitle "查看分支和代码变更". Composition: real branch graph.'}
                for aspect in ("3x4", "4x3", "16x9")},
        }
        args = type("Args", (), {"title": title})()
        COVER.lock_known_title(args, analysis)
        for item in analysis["prompts"].values():
            self.assertNotIn("on line", item["prompt"])
            self.assertEqual(item["prompt"].count("Title text:"), 1)
            self.assertEqual(item["prompt"].count("with exact line breaks"), 1)
            self.assertIn('with a smaller subtitle "查看分支和代码变更"', item["prompt"])
            self.assertIn("Composition: real branch graph.", item["prompt"])
        before = copy.deepcopy(analysis)
        COVER.lock_known_title(args, analysis)
        self.assertEqual(analysis, before)

    def test_portrait_pipeline_keeps_composite_without_reserving_layout_space(self):
        asset = ROOT / "assets/product-logos/codex-openai.png"
        with patch.dict(COVER.DEFAULT_CREATOR_PORTRAIT_OVERLAY, {"path": asset}):
            manifest, analysis = self.run_pipeline(
                extra=("--default-creator-portrait",), prompt="Create a clean cover."
            )
        self.assertTrue(analysis["creator_portrait_plan"]["enabled"])
        self.assertEqual(analysis["creator_portrait_plan"]["mode"], "local_code_composite")
        self.assertTrue(Path(manifest["creator_portrait_overlay"]["path"]).is_file())
        outputs = [json.dumps(self.last_analysis_messages, ensure_ascii=False),
                   json.dumps(analysis["creator_portrait_plan"])]
        outputs.extend(Path(path).read_text() for path in manifest["prompt_sidecars"].values())
        for text in outputs:
            self.assertNotIn("overlay-safe", text)
            self.assertNotIn("reserve_base_area", text)
            self.assertNotIn("safe_area", text)
            self.assertNotIn("x=48%-100%", text)
            self.assertNotIn("remain unobstructed", text)
        for prompt in analysis["prompts"].values():
            self.assertIn("person-free", prompt["prompt"])
            self.assertIn("deterministic local code", prompt["prompt"])

    def test_reapplying_guards_does_not_duplicate_title_instructions(self):
        manifest, analysis = self.run_pipeline(title="确定标题")
        before = copy.deepcopy(analysis["prompts"])
        args = type("Args", (), {"title": "确定标题", "default_creator_portrait": False, "allow_subtitle": True})()
        COVER.apply_script_guards(args, analysis, Path(manifest["analysis_path"]).parent, [])
        self.assertEqual(analysis["prompts"], before)

    def test_parse_aspect_spec_supports_subsets_and_rejects_invalid(self):
        self.assertEqual(COVER.parse_aspect_spec("all"), ("3x4", "4x3", "16x9"))
        self.assertEqual(COVER.parse_aspect_spec("both"), ("3x4", "4x3"))
        self.assertEqual(COVER.parse_aspect_spec("4x3,3x4"), ("3x4", "4x3"))
        self.assertEqual(COVER.parse_aspect_spec("4x3,16x9"), ("4x3", "16x9"))
        self.assertEqual(COVER.parse_aspect_spec("16x9"), ("16x9",))
        with self.assertRaises(ValueError):
            COVER.parse_aspect_spec("1x1")

    def test_generate_images_streams_inline_portrait_composite_and_updates_cover_state(self):
        from PIL import Image
        import base64

        portrait = self.work / "portrait.png"
        Image.new("RGBA", (120, 160), (255, 0, 0, 200)).save(portrait, format="PNG")
        overlay = {"label": "configured_creator_portrait", "path": str(portrait), "role": "local_code_composite"}
        cover_state = self.work / "demo.cover-state.json"

        def make_b64_png(w: int, h: int) -> str:
            buf = io.BytesIO()
            Image.new("RGB", (w, h), (245, 248, 252)).save(buf, format="PNG")
            return base64.b64encode(buf.getvalue()).decode("ascii")

        args = type("Args", (), {
            "aspect": "both",
            "portrait_size": "960x1280",
            "landscape_size": "1280x960",
            "bilibili_size": "1280x720",
            "generation_only": True,
            "image_model": "openai/gpt-image-2.5-flare",
            "api_base": "https://zenmux.ai/api/v1",
            "timeout": 30,
            "default_creator_portrait": True,
            "cover_state_file": cover_state,
        })()
        analysis = {
            "selected_frame": {"label": "input_01", "path": ""},
            "prompts": {
                "3x4": {"prompt": "Generate 3x4 cover"},
                "4x3": {"prompt": "Generate 4x3 cover"},
                "16x9": {"prompt": "Generate 16x9 cover"},
            },
        }
        sidecars = COVER.save_prompt_sidecars(args, self.work, analysis, [])
        self.assertEqual(set(sidecars.keys()), {"3x4", "4x3"})

        def fake_post_json(url, payload, api_key, timeout):
            w, h = (int(v) for v in payload["size"].split("x"))
            return {"data": [{"b64_json": make_b64_png(w, h)}]}

        records: dict = {}
        with patch.object(COVER, "post_json", side_effect=fake_post_json):
            delivered = COVER.generate_images(
                args, "fake-key", self.work, self.work, "demo", analysis, [], sidecars,
                creator_portrait_overlay=overlay, portrait_records_out=records,
            )
        self.assertEqual(set(delivered.keys()), {"3x4", "4x3"})
        self.assertEqual(set(records.keys()), {"3x4", "4x3"})
        self.assertFalse((self.work / "demo_16x9.png").exists())
        state_payload = json.loads(cover_state.read_text(encoding="utf-8"))
        self.assertEqual(state_payload["aspects"]["3x4"]["status"], "generated")
        self.assertEqual(state_payload["aspects"]["4x3"]["status"], "generated")
        self.assertNotIn("16x9", state_payload["aspects"])

    def test_logo_icon_only_guard_triggers_when_title_contains_logo_brand(self):
        minimax_logo = ROOT / "assets/product-logos/minimax.png"
        logo_ref = [{"label": "logo_01_minimax", "path": str(minimax_logo)}]
        with patch.object(
            sys,
            "argv",
            ["generate_oil_cover.py", "--image", "source.png", "--title", "MiniMax M4 效果如何？"],
        ):
            args = COVER.parse_args()
        msgs = COVER.build_analysis_messages(args, [], logo_ref, None, "", "")
        self.assertIn("icon-only", msgs[0]["content"])
        self.assertIn("STRICTLY DO NOT render or repeat the brand or model name text", msgs[0]["content"])
        self.assertIn("icon-only", msgs[1]["content"][0]["text"])
        self.assertIn("STRICTLY NO repeated brand or model name text", msgs[1]["content"][0]["text"])

        manifest, analysis = self.run_pipeline(
            title="MiniMax M4 效果如何？",
            extra=("--logo", str(minimax_logo)),
            prompt='Title text: "MiniMax M4 效果如何？". Place small product logo + small brand name above line 1.',
        )
        self.assertEqual(analysis["title"]["line_breaks"], ["MiniMax M4", "效果如何？"])
        for item in analysis["prompts"].values():
            text = item["prompt"]
            self.assertIn("icon-only", text)
            self.assertIn("STRICTLY DO NOT render or repeat the brand or model name text", text)
            self.assertNotIn("logo + small brand name", text.lower())
        before = copy.deepcopy(analysis["prompts"])
        guard_args = type(
            "Args",
            (),
            {"title": "MiniMax M4 效果如何？", "default_creator_portrait": False, "allow_subtitle": True},
        )()
        COVER.apply_script_guards(guard_args, analysis, Path(manifest["analysis_path"]).parent, manifest["logos"])
        self.assertEqual(analysis["prompts"], before)

        # Case-, space-, and hyphen-insensitive matching.
        self.assertTrue(COVER.title_contains_logo_brand("mini-max M4 真实体验", logo_ref))
        nano_ref = [{"label": "logo_01_nano-banana", "path": str(ROOT / "assets/product-logos/nano-banana.png")}]
        self.assertTrue(COVER.title_contains_logo_brand("Nano Banana 3 实测怎么样？", nano_ref))

    def test_logo_icon_only_guard_does_not_trigger_when_title_omits_logo_brand(self):
        minimax_logo = ROOT / "assets/product-logos/minimax.png"
        logo_ref = [{"label": "logo_01_minimax", "path": str(minimax_logo)}]
        with patch.object(
            sys,
            "argv",
            ["generate_oil_cover.py", "--image", "source.png", "--title", "AI写网页 少点AI味"],
        ):
            args = COVER.parse_args()
        msgs = COVER.build_analysis_messages(args, [], logo_ref, None, "", "")
        self.assertIn("verified supplied product logo image + refined small brand name", msgs[0]["content"])
        self.assertNotIn("icon-only", msgs[0]["content"])
        self.assertNotIn("icon-only", msgs[1]["content"][0]["text"])

        _, analysis = self.run_pipeline(
            title="AI写网页 少点AI味",
            extra=("--logo", str(minimax_logo)),
            prompt='Title text: "AI写网页 少点AI味". Place product logo + refined small brand name above line 1.',
        )
        for item in analysis["prompts"].values():
            text = item["prompt"]
            self.assertNotIn("icon-only", text)
            self.assertNotIn("STRICTLY DO NOT render or repeat the brand or model name text", text)
            self.assertIn("Product identity guard:", text)


if __name__ == "__main__":
    unittest.main()
