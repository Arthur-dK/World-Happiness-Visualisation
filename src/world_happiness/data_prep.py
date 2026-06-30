"""Load and harmonise World Happiness Report CSV files (2015–2019)."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

EXPECTED_COLUMNS = [
    "Country",
    "Overall rank",
    "Happiness Score",
    "GDP per capita",
    "Family",
    "Healthy life expectancy",
    "Freedom",
    "Perceptions of corruption",
    "Generosity",
    "year",
    "region",
    "Combined Factors",
]

CONTINENT_MAPPING: dict[str, str] = {
    "Switzerland": "Europe",
    "Iceland": "Europe",
    "Denmark": "Europe",
    "Norway": "Europe",
    "Finland": "Europe",
    "Netherlands": "Europe",
    "Sweden": "Europe",
    "New Zealand": "Oceania",
    "Australia": "Oceania",
    "United States": "North America",
    "Israel": "Asia",
    "Austria": "Europe",
    "Costa Rica": "North America",
    "United Kingdom": "Europe",
    "Germany": "Europe",
    "Belgium": "Europe",
    "Ireland": "Europe",
    "Luxembourg": "Europe",
    "Mexico": "North America",
    "Singapore": "Asia",
    "United Arab Emirates": "Asia",
    "Colombia": "South America",
    "France": "Europe",
    "Thailand": "Asia",
    "Spain": "Europe",
    "Chile": "South America",
    "Qatar": "Asia",
    "Brazil": "South America",
    "Argentina": "South America",
    "Taiwan": "Asia",
    "Uruguay": "South America",
    "Panama": "North America",
    "Guatemala": "North America",
    "Japan": "Asia",
    "Saudi Arabia": "Asia",
    "Nigeria": "Africa",
    "South Africa": "Africa",
    "India": "Asia",
    "China": "Asia",
    "Italy": "Europe",
    "Ecuador": "South America",
    "Malta": "Europe",
    "Russia": "Europe",
    "Poland": "Europe",
    "Indonesia": "Asia",
    "Philippines": "Asia",
    "Peru": "South America",
    "Latvia": "Europe",
    "Slovenia": "Europe",
    "Lithuania": "Europe",
    "Slovakia": "Europe",
    "Estonia": "Europe",
    "Romania": "Europe",
    "Croatia": "Europe",
    "Malaysia": "Asia",
    "Portugal": "Europe",
    "Hungary": "Europe",
    "Greece": "Europe",
    "Cyprus": "Europe",
    "Serbia": "Europe",
    "Bolivia": "South America",
    "Paraguay": "South America",
    "Vietnam": "Asia",
    "Montenegro": "Europe",
    "Dominican Republic": "North America",
    "Bosnia and Herzegovina": "Europe",
    "Hong Kong": "Asia",
    "Macedonia": "Europe",
    "Laos": "Asia",
    "Albania": "Europe",
    "Bangladesh": "Asia",
    "Venezuela": "South America",
    "Georgia": "Asia",
    "Azerbaijan": "Asia",
    "Lebanon": "Asia",
    "Belarus": "Europe",
    "Turkey": "Asia",
    "Pakistan": "Asia",
    "Iran": "Asia",
    "Ukraine": "Europe",
    "Iraq": "Asia",
    "Egypt": "Africa",
    "Kenya": "Africa",
    "Algeria": "Africa",
    "Mauritania": "Africa",
    "Honduras": "North America",
    "Zambia": "Africa",
    "Ethiopia": "Africa",
    "Uganda": "Africa",
    "Burkina Faso": "Africa",
    "Cameroon": "Africa",
    "Madagascar": "Africa",
    "Tanzania": "Africa",
    "Liberia": "Africa",
    "Guinea": "Africa",
    "Yemen": "Asia",
    "Syria": "Asia",
    "Afghanistan": "Asia",
    "South Sudan": "Africa",
    "Central African Republic": "Africa",
    "Burundi": "Africa",
    "Togo": "Africa",
    "Benin": "Africa",
    "Niger": "Africa",
    "Mali": "Africa",
    "Chad": "Africa",
    "Sierra Leone": "Africa",
    "Democratic Republic of Congo": "Africa",
    "Congo (Brazzaville)": "Africa",
    "Gabon": "Africa",
    "Senegal": "Africa",
    "Zimbabwe": "Africa",
    "Mozambique": "Africa",
    "Angola": "Africa",
    "Somalia": "Africa",
    "Malawi": "Africa",
    "Sudan": "Africa",
    "Djibouti": "Africa",
    "Comoros": "Africa",
    "Lesotho": "Africa",
    "Eswatini": "Africa",
    "Botswana": "Africa",
    "Namibia": "Africa",
    "Gambia": "Africa",
    "Cote d'Ivoire": "Africa",
    "Ghana": "Africa",
    "Rwanda": "Africa",
    "Tunisia": "Africa",
    "Libya": "Africa",
    "Kuwait": "Asia",
    "Bahrain": "Asia",
    "Oman": "Asia",
    "Jordan": "Asia",
    "Palestine": "Asia",
    "Nepal": "Asia",
    "Sri Lanka": "Asia",
    "Mongolia": "Asia",
    "Kyrgyzstan": "Asia",
    "Kazakhstan": "Asia",
    "Uzbekistan": "Asia",
    "Turkmenistan": "Asia",
    "Tajikistan": "Asia",
    "Bhutan": "Asia",
    "Cambodia": "Asia",
    "Myanmar": "Asia",
    "East Timor": "Asia",
    "Brunei": "Asia",
    "Fiji": "Oceania",
    "Vanuatu": "Oceania",
    "Papua New Guinea": "Oceania",
    "Solomon Islands": "Oceania",
    "El Salvador": "North America",
    "Belize": "North America",
    "Nicaragua": "North America",
    "Cuba": "North America",
    "Haiti": "North America",
    "Jamaica": "North America",
    "Barbados": "North America",
    "St. Lucia": "North America",
    "Grenada": "North America",
    "Antigua and Barbuda": "North America",
    "St. Kitts and Nevis": "North America",
    "Bahamas": "North America",
    "Saint Vincent and the Grenadines": "North America",
    "Puerto Rico": "North America",
    "Suriname": "South America",
    "Guyana": "South America",
    "Czech Republic": "Europe",
    "South Korea": "Asia",
    "Taiwan Province of China": "Asia",
    "North Cyprus": "Europe",
    "Hong Kong S.A.R., China": "Asia",
    "Congo (Kinshasa)": "Africa",
    "Somaliland region": "Africa",
    "Syrian Arab Republic": "Asia",
    "Trinidad & Tobago": "North America",
    "Northern Cyprus": "Europe",
    "Morocco": "Africa",
    "Canada": "North America",
    "Trinidad and Tobago": "North America",
    "Moldova": "Europe",
    "Kosovo": "Europe",
    "Mauritius": "Africa",
    "Swaziland": "Africa",
    "Palestinian Territories": "Asia",
    "Armenia": "Europe",
    "Bulgaria": "Europe",
    "North Macedonia": "Europe",
    "Ivory Coast": "Europe",
    "Somaliland Region": "Africa",
}


def _load_yearly_frames(data_dir: Path) -> list[pd.DataFrame]:
    """Read and harmonise each yearly CSV into a common schema."""
    d1 = pd.read_csv(data_dir / "2015.csv")
    d2 = pd.read_csv(data_dir / "2016.csv")
    d3 = pd.read_csv(data_dir / "2017.csv")
    d4 = pd.read_csv(data_dir / "2018.csv")
    d5 = pd.read_csv(data_dir / "2019.csv")

    d1["year"] = 2015
    d2["year"] = 2016
    d3["year"] = 2017
    d4["year"] = 2018
    d5["year"] = 2019

    d1.rename(
        columns={
            "Happiness Rank": "Overall rank",
            "Economy (GDP per Capita)": "GDP per capita",
            "Health (Life Expectancy)": "Healthy life expectancy",
            "Trust (Government Corruption)": "Perceptions of corruption",
        },
        inplace=True,
    )
    d2.rename(
        columns={
            "Happiness Rank": "Overall rank",
            "Economy (GDP per Capita)": "GDP per capita",
            "Health (Life Expectancy)": "Healthy life expectancy",
            "Trust (Government Corruption)": "Perceptions of corruption",
        },
        inplace=True,
    )
    d3.rename(
        columns={
            "Happiness.Rank": "Overall rank",
            "Happiness.Score": "Happiness Score",
            "Economy..GDP.per.Capita.": "GDP per capita",
            "Health..Life.Expectancy.": "Healthy life expectancy",
            "Trust..Government.Corruption.": "Perceptions of corruption",
        },
        inplace=True,
    )
    d4.rename(
        columns={
            "Freedom to make life choices": "Freedom",
            "Social support": "Family",
            "Country or region": "Country",
            "Score": "Happiness Score",
        },
        inplace=True,
    )
    d5.rename(
        columns={
            "Freedom to make life choices": "Freedom",
            "Social support": "Family",
            "Country or region": "Country",
            "Score": "Happiness Score",
        },
        inplace=True,
    )

    d1 = d1.drop(columns=["Region", "Standard Error", "Dystopia Residual"])
    d2 = d2.drop(
        columns=[
            "Region",
            "Lower Confidence Interval",
            "Upper Confidence Interval",
            "Dystopia Residual",
        ]
    )
    d3 = d3.drop(columns=["Whisker.high", "Whisker.low", "Dystopia.Residual"])

    return [d1, d2, d3, d4, d5]


def _add_derived_columns(data: pd.DataFrame) -> pd.DataFrame:
    """Add region and combined non-GDP factor scores."""
    data = data.copy()
    data["region"] = data["Country"].map(CONTINENT_MAPPING).fillna("Unknown")
    data["Combined Factors"] = (
        data["Family"].fillna(0)
        + data["Healthy life expectancy"].fillna(0)
        + data["Freedom"].fillna(0)
        + data["Perceptions of corruption"].fillna(0)
        + data["Generosity"].fillna(0)
    )
    return data


def load_and_prepare_data(data_dir: str | Path) -> pd.DataFrame:
    """
    Load World Happiness Report CSVs from ``data_dir`` and return a merged table.

    Expects files named ``2015.csv`` through ``2019.csv``.
    """
    data_dir = Path(data_dir)
    frames = _load_yearly_frames(data_dir)
    data = pd.concat(frames, ignore_index=True)
    return _add_derived_columns(data)
