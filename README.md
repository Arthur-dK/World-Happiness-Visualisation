# World Happiness Visualisation

An interactive data story exploring what drives national happiness, built from the [World Happiness Report](https://www.kaggle.com/datasets/unsdsn/world-happiness/data) (2015–2019). The project combines data cleaning, statistical modelling, and five narrative visualisations to show that wellbeing depends on more than GDP alone. 

The notebook "world_happiness_analysis.ipynb" contains the full story, all visualisations used in the proper context and description, and justifications for all design choices made to facilitate it. It is located in the 'notebooks' folder.

> University project - Information Presentation & Visualisation (AE2)

## Highlights

- **5 interactive visualisations** - choropleth world map, feature-importance charts, time-series with regional comparison, GDP scatter plot, and a causal comparison chart
- **User-tested design** - iterated based on feedback from lay and technical audiences
- **Reproducible pipeline** - shared data-prep module with automated tests
- **Tech stack** - Python, Pandas, Altair, scikit-learn, Plotly, Seaborn

## Visualisations


| #   | Chart                            | Purpose                                         |
| --- | -------------------------------- | ----------------------------------------------- |
| 1   | Choropleth world map             | Global overview of average happiness by country |
| 2   | Permutation importance bar chart | Which factors best predict happiness scores     |
| 3   | Interactive line chart           | Country trends vs regional averages over time   |
| 4   | GDP vs happiness scatter         | Strength of the wealth–wellbeing relationship   |
| 5   | Combined factors vs GDP          | Social drivers compared to economic output      |


Exported HTML files are written to `outputs/` when you run the notebook.

## Quick start

### 1. Clone and install

```bash
git clone https://github.com/YOUR_USERNAME/world-happiness-visualisation.git
cd world-happiness-visualisation
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -e ".[dev]"
```

### 2. Add the data

Download the CSV files from [Kaggle](https://www.kaggle.com/datasets/unsdsn/world-happiness/data) and place them in `data/`. See [data/README.md](data/README.md) for details.

### 3. Run the notebook

```bash
jupyter notebook notebooks/world_happiness_analysis.ipynb
```

Run all cells top to bottom. Interactive charts render inline; standalone HTML exports appear in `outputs/`.

### 4. Run tests

```bash
pytest
```

## Project structure

```
world-happiness-visualisation/
├── .github/workflows/ci.yml   # Automated tests on push
├── data/                      # Raw CSVs (not committed - download from Kaggle)
│   └── README.md
├── notebooks/
│   └── world_happiness_analysis.ipynb
├── outputs/                   # Generated HTML visualisations
├── src/
│   └── world_happiness/
│       └── data_prep.py       # Shared data loading & cleaning
├── tests/
│   ├── fixtures/              # Minimal CSV samples for unit tests
│   └── test_data_prep.py
├── LICENSE
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Key findings

- Wealth correlates with happiness, but the relationship plateaus at higher GDP levels.
- Social support, health, freedom, and trust contribute strongly to life satisfaction.
- Combined social factors can predict happiness as well as - or better than - GDP alone.
- Correlation does not imply causation: economic prosperity and wellbeing likely reinforce each other.

## Methodology

1. **Data preparation** - Harmonised five yearly datasets with inconsistent column names into a single panel (2015–2019).
2. **Feature engineering** - Added continent `region` and a `Combined Factors` score (sum of non-GDP wellbeing drivers).
3. **Modelling** - Random forest regression with permutation importance to rank predictors.
4. **Visualisation** - Altair for interactive charts; design choices documented in the notebook.
5. **User testing** - Two rounds of feedback informed interactivity cues, typography, and the final narrative arc.

## Licence

Code is released under the [MIT Licence](LICENSE). Survey data is public domain via the World Happiness Report / Gallup World Poll.

## Author

**Arthur de Kroon**
