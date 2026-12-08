"""Every niche pack's campaign-template.yaml must pass campaign_build's checks with no errors or warnings,
and no template keyword may match the pack's own starter negatives. No API calls."""
import copy
from pathlib import Path

import pytest
import yaml

import campaign_build as cb

REPO = Path(__file__).resolve().parent.parent
PACKS = sorted(p.parent.name for p in (REPO / "niches").glob("*/campaign-template.yaml"))


def cfg_for(niche: str) -> dict:
    return {"customer_id": "1234567890", "niche": niche, "competitors": ["example rival company"],
            "safety": {"allowed_customer_ids": ["1234567890"], "max_ops_per_run": 500, "max_daily_budget": 300}}


def test_every_pack_has_a_template():
    packs = sorted(p.name for p in (REPO / "niches").iterdir() if (p / "negatives.yaml").exists())
    assert packs == PACKS


@pytest.mark.parametrize("niche", PACKS)
def test_template_passes_spec_checks(niche):
    spec = yaml.safe_load((REPO / "niches" / niche / "campaign-template.yaml").read_text())
    errs, warns = cb.check_spec(copy.deepcopy(spec), cfg_for(niche))
    assert errs == [] and warns == []


@pytest.mark.parametrize("niche", PACKS)
def test_template_keywords_not_blocked_by_pack_negatives(niche):
    spec = yaml.safe_load((REPO / "niches" / niche / "campaign-template.yaml").read_text())
    cfg = cfg_for(niche)
    errs, warns = cb.keyword_conflicts(spec, cfg, set(cb.niche_negatives(cfg)))
    assert errs == [] and warns == []
