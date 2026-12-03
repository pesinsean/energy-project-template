import pytest

from energy_project.units import energy_mwh


def test_five_minute_interval():
    assert energy_mwh(12.0, 5) == pytest.approx(1.0)


def test_hourly_interval_is_identity():
    assert energy_mwh(3.5, 60) == pytest.approx(3.5)


def test_rejects_non_positive_interval():
    with pytest.raises(ValueError):
        energy_mwh(1.0, 0)
