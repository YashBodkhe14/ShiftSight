# Project notes

## Data

`data/Absenteeism_data.csv` has 700 absences by 34 employees, dated 6 July 2015 to 31 May 2018, with no missing values. `data/Absenteeism_new_data.csv` has 40 absences from June 2018, without the hours.

| Column | Meaning | In the model |
| --- | --- | --- |
| ID | Employee number | No |
| Reason for Absence | Code from 0 to 28 | As four groups |
| Date | Day first, `dd/mm/yyyy` | Month only |
| Transportation Expense | Travel cost | Yes |
| Distance to Work | Kilometres | No |
| Age | Years | Yes |
| Daily Work Load Average | Minutes | No |
| Body Mass Index | BMI | Yes |
| Education | 1 is high school, 2 to 4 are higher | As 0 or 1 |
| Children, Pets | Number of each | Yes |
| Absenteeism Time in Hours | Length of the absence | Used to make the target |

Reason groups:

| Group | Codes | Meaning | Training rows |
| --- | --- | --- | --- |
| Reason_1 | 1 to 14 | Diseases | 175 |
| Reason_2 | 15 to 17 | Pregnancy, childbirth and congenital conditions | 6 |
| Reason_3 | 18 to 21 | Symptoms, injuries and external causes | 63 |
| Reason_4 | 22 to 28 | Appointments and other light reasons | 418 |

The other 38 rows have code 0, meaning no reason given.

## Model

- **Target:** 1 if the absence is longer than the median of 3 hours, otherwise 0. 45.6% of rows are 1.
- **Features:** 11. Day of the week, daily workload and distance to work were dropped because their weights were close to zero.
- **Scaling:** `CustomScaler` standardises the numeric columns and leaves the yes/no columns alone.
- **Split:** 80% training and 20% test, with `random_state=20`.
- **Algorithm:** scikit-learn's `LogisticRegression` with default settings.

| Check | Accuracy |
| --- | --- |
| Training set | 77.3% |
| Test set | 75.0% |
| 5-fold cross-validation, repeated 10 times | 75.5% |
| 5-fold, keeping each employee in one fold | 68.6% |

The last two checks were run separately and are not in the notebooks.

## Database and dashboard

Notebook 3 writes 13 columns to the `predicted_outputs` table: the 11 features, the probability and the 0 or 1 prediction. Each run replaces the earlier rows.

The Tableau workbook has three sheets: Age vs Probability, Reasons vs Probabilities, and Transportation and Children vs Probabilities. It reads a CSV file, not MySQL.

## Changes from the 2023 version

- **Dates fixed.** The 2023 training file had the day and month swapped in 245 of 700 rows. Dates are now always read as day first.
- **Prediction code fixed.** It ignored the file names it was given, and it could miss a reason group if the new data had no code 0.
- **Scaling fixed.** The scaler now learns from the training rows only.
- **Password removed.** The MySQL login now comes from a `.env` file.
- **SQL made safer.** Rows are inserted with parameters instead of a hand-built query string.
- **Code tidied.** The notebooks were shortened, and shared code moved to `src/`.

The Tableau files still show the 2023 predictions, which marked 16 of the 40 new absences as excessive. The updated model marks 17, and no probability moved by more than 5 percentage points.

## Limits

- There are only 34 employees, and accuracy drops on people the model has not seen.
- Reason_2 has 6 training rows, so its weight is not reliable.
- Health, age and family details are sensitive. This is a learning project and should not be used for decisions about real employees.
