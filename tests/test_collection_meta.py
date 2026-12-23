"""Tests for _load_collection_meta() against the real locale/<lang>/
collection.voc + collection_meta.json files - not mocked, since the
whole point is verifying the actual bundled translations load and
parse correctly for every supported language (see
ovos-common-reading-pipeline-plugin#26)."""
import pytest


@pytest.mark.parametrize("lang,expected_collection,alias", [
    ("en-us", "The Arabian Nights", "arabian nights"),
    ("fr-fr", "Les Mille et Une Nuits", "mille et une nuits"),
    ("it-it", "Le mille e una notte", "mille e una notte"),
])
def test_load_collection_meta_per_language(skill, monkeypatch, lang, expected_collection, alias):
    monkeypatch.setattr(type(skill), "lang", lang, raising=False)

    skill._load_collection_meta()

    assert skill._author_name is None  # the Nights have no author to name
    assert skill._collection_name == expected_collection
    assert alias in skill._collection_aliases


def test_load_collection_meta_falls_back_for_english_variant(skill, monkeypatch):
    """en-gb has no dedicated locale folder - OVOS's own resource
    resolution (langcodes.tag_distance) should fall back to en-us
    automatically, with no special-casing needed here."""
    monkeypatch.setattr(type(skill), "lang", "en-gb", raising=False)

    skill._load_collection_meta()

    assert skill._collection_name == "The Arabian Nights"


def test_french_alias_matches_french_phrasing(skill, monkeypatch):
    monkeypatch.setattr(type(skill), "lang", "fr-fr", raising=False)
    skill._load_collection_meta()

    assert skill._matches_collection_hint("les mille et une nuits") is True


def test_every_language_has_a_wikisource_collection_and_a_locale(skill):
    """A language with a collection.voc has a Wikisource edition and the
    other way round. A locale with only skill.json (the store's text in a
    language Wikisource has no edition in, e.g. da-dk) doesn't count, and
    neither does one with only some texts yet (OVOS Localize sends one file
    at a time), which has no skill.json."""
    import os
    from conftest import skill_module
    locale = os.path.join(skill.res_dir, "locale")
    locales = {name.split("-")[0] for name in os.listdir(locale)
               if all(os.path.isfile(os.path.join(locale, name, f)) for f in ("collection.voc", "skill.json"))}
    assert locales == set(skill_module.WIKISOURCE_COLLECTIONS)
