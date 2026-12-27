# ShiftSight

Predicts which employee absences are likely to run long, saves the predictions to MySQL and explores them in Tableau.

![Average predicted probability by age, in Tableau](tableau/screenshots/age_vs_probability.jpeg)

## How it works

1. **Preprocess:** 700 absence records are cleaned and turned into numeric features with pandas.
2. **Train:** a logistic regression learns to spot absences longer than the median of 3 hours.
3. **Score:** the saved model scores 40 new absences.
4. **Store:** the predictions are written to a MySQL table.
5. **Explore:** Tableau charts compare the predictions with age, reason for absence, transport cost and number of children.

## Results

| Measure | Accuracy |
| --- | --- |
| Test set (140 absences) | 75.0% |
| Always guessing the larger class | 52.9% |
| Tested on employees the model has not seen | about 69% |

The reason for the absence matters most. Among the other features, a higher transport cost raises the odds the most.

## Tech

Python, pandas, NumPy, scikit-learn, Jupyter, MySQL (PyMySQL) and Tableau.

## Run it

You need Python 3.10 or newer. MySQL is only needed for the last part of notebook 3.

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS or Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook
```

Run the notebooks in order, because each one uses files the previous one saves in `output/`:

1. `notebooks/01_preprocessing.ipynb`
2. `notebooks/02_logistic_regression.ipynb`
3. `notebooks/03_mysql_integration.ipynb`

For the MySQL part, run `sql/schema.sql`, then copy `.env.example` to `.env` and fill in your login.

To see the charts, open `tableau/ShiftSight.twb`. If Tableau asks for the data, choose `Absenteeism_new_data_.csv` in the same folder.

## Folders

| Folder | Contents |
| --- | --- |
| `data/` | Training data and the new absences to score |
| `notebooks/` | The three steps, with their outputs |
| `src/` | Shared preprocessing, scaling and prediction code |
| `sql/` | The MySQL table |
| `tableau/` | Workbook, its data and screenshots |
| `docs/` | [Detailed project notes](docs/PROJECT_NOTES.md) |

## Credits

I built this while following the 365 Careers course [Python + SQL + Tableau: Integrating Python, SQL, and Tableau](https://www.udemy.com/course/python-sql-tableau-integrating-python-sql-and-tableau/). The exercise and overall approach come from that course.

The data is adapted from [Absenteeism at work](https://doi.org/10.24432/C5X882) by Andrea Martiniano and Ricardo Ferreira (UCI Machine Learning Repository, CC BY 4.0).
