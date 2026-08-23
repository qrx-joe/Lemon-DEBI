"""校验 storyboard/storyboard.yaml 是否满足比赛评审的结构与用语约束。

事实源：production/approvals.md、production/brand.md、production/creative.md。
运行：uv run pytest tests/test_storyboard.py
"""

from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[1]
STORYBOARD_PATH = REPO_ROOT / "storyboard" / "storyboard.yaml"

EXPECTED_SHOT_IDS = [f"S{n:02d}" for n in range(1, 12)]
TOTAL_DURATION = 58

REQUIRED_SHOT_KEYS = {
    "id",
    "duration",
    "purpose",
    "generation",
    "visual",
    "camera",
    "lighting",
    "references",
    "super",
    "transition",
    "audio",
    "acceptance",
    "status",
}

ALLOWED_GENERATION_MODES = {
    "image_to_video",
    "text_to_video",
    "first_last_frame",
    "composite",
}

# 只有 S09-S11 使用真实产品 PNG 合成；S01-S08 不出现包装。
PRODUCT_SHOT_IDS = {"S09", "S10", "S11"}
PRODUCT_PNG = "assets/product/cloudy-series/lemon/云雾柠檬470mL.png"

# approvals.md 批准可作为 Super 的用语。
APPROVED_SUPERS = {
    "生。",
    "鲜食级好果",
    "12H 鲜榨",
    "整果冷榨",
    "生爽冒泡",
    "云雾柠檬",
    "新一代果汁气泡",
    "生爽发生",
}

# 不得进入本片文字层。
FORBIDDEN_SUPERS = {"无添加", "低温锁鲜", "整果冷压", "第一", "首创", "最佳", "领先"}


@pytest.fixture(scope="module")
def storyboard():
    with STORYBOARD_PATH.open(encoding="utf-8") as fh:
        return yaml.safe_load(fh)


@pytest.fixture(scope="module")
def shots(storyboard):
    return storyboard["shots"]


def _super_texts(shot):
    """返回该镜头 Super 里的全部文字（不含 logo 引用）。"""
    sup = shot.get("super")
    if not sup:
        return []
    return list(sup.get("text", []))


def test_storyboard_file_exists():
    assert STORYBOARD_PATH.is_file(), f"缺少 {STORYBOARD_PATH}"


def test_shot_ids_are_continuous(shots):
    ids = [s["id"] for s in shots]
    assert ids == EXPECTED_SHOT_IDS, f"镜头必须为 S01-S11 连续：{ids}"


def test_total_duration_is_58(storyboard, shots):
    total = sum(s["duration"] for s in shots)
    assert total == TOTAL_DURATION, f"总时长必须严格等于 58 秒，实际 {total}"
    assert storyboard["meta"]["total_duration"] == TOTAL_DURATION


def test_each_shot_has_required_keys(shots):
    for shot in shots:
        missing = REQUIRED_SHOT_KEYS - set(shot.keys())
        assert not missing, f"{shot.get('id')} 缺少字段：{missing}"


def test_generation_modes_are_allowed(shots):
    for shot in shots:
        mode = shot["generation"]["mode"]
        assert mode in ALLOWED_GENERATION_MODES, f"{shot['id']} 非法 generation.mode：{mode}"


def test_reference_paths_exist(shots):
    for shot in shots:
        refs = shot["references"]
        if not refs:
            continue
        assert isinstance(refs, dict), f"{shot['id']} references 必须为映射或空列表"
        for label, rel in refs.items():
            assert (REPO_ROOT / rel).exists(), f"{shot['id']} 引用不存在：{label} -> {rel}"


def test_product_png_only_in_product_shots(shots):
    for shot in shots:
        refs = shot["references"] or {}
        rel_paths = set(refs.values()) if isinstance(refs, dict) else set()
        has_product = PRODUCT_PNG in rel_paths
        if shot["id"] in PRODUCT_SHOT_IDS:
            assert has_product, f"{shot['id']} 应引用产品 PNG"
        else:
            assert not has_product, f"{shot['id']} 不应出现产品包装"


def test_supers_only_use_approved_language(shots):
    for shot in shots:
        for text in _super_texts(shot):
            assert text in APPROVED_SUPERS, f"{shot['id']} 使用未批准 Super：{text}"
            assert text not in FORBIDDEN_SUPERS, f"{shot['id']} 使用禁用 Super：{text}"


def test_no_forbidden_super_anywhere(shots):
    for shot in shots:
        for text in _super_texts(shot):
            assert text not in FORBIDDEN_SUPERS, f"{shot['id']} 出现禁用文字：{text}"


def test_silent_shots_have_no_super(shots):
    # approvals：S01、S06、S08、S10 不放 Super。
    silent = {"S01", "S06", "S08", "S10"}
    for shot in shots:
        if shot["id"] in silent:
            assert not _super_texts(shot), f"{shot['id']} 不应有 Super"


def test_no_people(storyboard):
    assert storyboard["meta"]["people"] is False


def test_output_format(storyboard):
    meta = storyboard["meta"]
    assert meta["aspect_ratio"] == "16:9"
    assert meta["resolution"] == "1920x1080"


def test_approval_status_valid(storyboard):
    status = storyboard["approval"]["status"]
    assert status in {"pending", "approved"}, f"非法 approval.status：{status}"
