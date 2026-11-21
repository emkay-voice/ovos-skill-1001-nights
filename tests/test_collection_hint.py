"""Tests for fuzzy collection_hint matching."""
import pytest


@pytest.mark.parametrize("hint", [
    "arabian nights", "Arabian Nights", "the arabian nights", "one thousand and one nights",
    "thousand and one nights", "1001 nights", "scheherazade",
])
def test_matches_known_aliases(skill, hint):
    assert skill._matches_collection_hint(hint) is True


@pytest.mark.parametrize("hint", ["grimm", "the brothers grimm", "andersen"])
def test_does_not_match_other_collections(skill, hint):
    assert skill._matches_collection_hint(hint) is False


def test_none_hint_matches_everyone(skill):
    assert skill._matches_collection_hint(None) is True


def test_empty_string_hint_matches_everyone(skill):
    assert skill._matches_collection_hint("") is True
