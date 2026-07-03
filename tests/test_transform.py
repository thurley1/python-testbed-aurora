from labpipeline.transform import Normalizer


def test_normalize_drops_none():
    n = Normalizer()
    assert n.normalize([None, 1.0]) == [1.0]


def test_clip_bounds():
    assert Normalizer.clip(5, 0, 3) == 3
