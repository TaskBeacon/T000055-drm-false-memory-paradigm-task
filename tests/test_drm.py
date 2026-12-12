from types import SimpleNamespace
import yaml
from pathlib import Path
from src.utils import build_drm_block_plan, summarize_recognition
import pytest


def test_foils_and_lure():
    for f in Path("config").glob("*.yaml"):
        st = SimpleNamespace(**yaml.safe_load(f.read_text(encoding="utf8"))["task"])
        foils = []
        for i,c in enumerate(st.conditions):
            plan = build_drm_block_plan(settings=st,condition=c,block_idx=i,trial_index=0,overall_seed=st.overall_seed)
            foils.extend(plan["foil_words"])
            assert len(plan["recognition_items"]) == 10
            assert c not in plan["list_label"].lower()
            for item in plan["recognition_items"]:
                assert item["correct_old"] == (item["word"] in plan["study_words"])
                assert item["correct_keys"] == (["3","4"] if item["item_type"]=="studied" else ["1","2"])
        assert len(set(foils)) == len(foils)
        with pytest.raises(ValueError):
            st.recognition_positions[0]=0
            build_drm_block_plan(settings=st,condition=c,block_idx=i,trial_index=0,overall_seed=st.overall_seed)


def test_timeout():
    rows=[dict(item_type="critical_lure",timed_out=True,response_old=None)]
    assert summarize_recognition(rows)["lure_old_rate"] is None
    rows.append(dict(item_type="critical_lure",timed_out=False,response_old=True,response_rating=3))
    assert summarize_recognition(rows)["lure_old_rate"] == 1.0
    assert summarize_recognition(rows)["mean_confidence"] == 3.0
