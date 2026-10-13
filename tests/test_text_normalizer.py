"""Text frontend regressions that do not require model checkpoints."""

import pytest

from indextts.utils.front import TextNormalizer


@pytest.mark.parametrize("text", ["v1", "V2", "u3", "U4", "i5", "I1", "ü2"])
def test_isolated_letter_labels_are_not_protected_as_pinyin(text):
    normalizer = TextNormalizer()
    protected, pinyin = normalizer.save_pinyin_tones(text)
    assert protected == text
    assert not pinyin


@pytest.mark.parametrize("text", ["v1", "V2", "u3", "U4", "i5", "I1"])
def test_letter_labels_do_not_select_chinese_normalization(text):
    assert not TextNormalizer().use_chinese(text)


@pytest.mark.parametrize(
    "text", ["a1", "e2", "o3", "yi1", "wu3", "yu2", "lv4", "nv3", "jv4", "xv1", "qve2", "chang2"]
)
def test_valid_pinyin_tones_remain_protected(text):
    protected, pinyin = TextNormalizer().save_pinyin_tones(text)
    assert pinyin == [text]
    assert text not in protected


@pytest.fixture(scope="module")
def normalizer():
    normalizer = TextNormalizer()
    normalizer.load()
    return normalizer


def test_mixed_chinese_circuit_labels_expand_the_numbers(normalizer):
    text = "当降至低于规定值时，v1、v2重新截止，v3导通。"
    assert normalizer.normalize(text) == "当降至低于规定值时,v一,v二重新截止,v三导通."


def test_pinyin_next_to_circuit_labels_is_preserved(normalizer):
    assert normalizer.normalize("lv4灯接通v1。") == "lv4灯接通v一."
