"""Tests for World Happiness data preparation."""

from pathlib import Path

import pandas as pd
import pytest

from world_happiness.data_prep import EXPECTED_COLUMNS, load_and_prepare_data

FIXTURES_DIR = Path(__file__).parent / "fixtures"


@pytest.fixture
def prepared_data() -> pd.DataFrame:
    return load_and_prepare_data(FIXTURES_DIR)


def test_loads_all_years(prepared_data: pd.DataFrame) -> None:
    assert set(prepared_data["year"].unique()) == {2015, 2016, 2017, 2018, 2019}
    assert len(prepared_data) == 10


def test_expected_columns_present(prepared_data: pd.DataFrame) -> None:
    for column in EXPECTED_COLUMNS:
        assert column in prepared_data.columns


def test_region_mapping(prepared_data: pd.DataFrame) -> None:
    switzerland = prepared_data.loc[prepared_data["Country"] == "Switzerland", "region"]
    assert switzerland.iloc[0] == "Europe"


def test_combined_factors_is_sum_of_social_features(prepared_data: pd.DataFrame) -> None:
    row = prepared_data.iloc[0]
    expected = (
        row["Family"]
        + row["Healthy life expectancy"]
        + row["Freedom"]
        + row["Perceptions of corruption"]
        + row["Generosity"]
    )
    assert row["Combined Factors"] == pytest.approx(expected)


def test_happiness_score_in_valid_range(prepared_data: pd.DataFrame) -> None:
    assert prepared_data["Happiness Score"].between(0, 10).all()


def test_missing_data_dir_raises(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        load_and_prepare_data(tmp_path / "nonexistent")
