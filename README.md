# Customer Master Migration (LEGACY to new SAP entity)

Transformation step of the ETL. The notebook reads the customer extract, profiles and checks it, cleans it, applies the transformation spec and writes `CustomerLoad.csv`.

## Run it
Needs Python 3.11 or later.

```bash
pip install -r requirements.txt
jupyter notebook CustomerMigration.ipynb
```

Then choose **Run > Run All Cells**. Start Jupyter from this folder, because the paths are relative. The notebook already contains its outputs, so it can also be read without running it.

## Contents
| Path | What it is |
|---|---|
| `CustomerMigration.ipynb` | The solution |
| `data/CustomerExtract.csv` | Input: customer extract |
| `data/TransformationSpec.xlsx` | Input: transformation spec, read by the notebook |
| `output/CustomerLoad.csv` | **Result**: load file, 100 customers x 43 fields |
| `output/DQ_Summary.csv` | Every data quality check, with result and action |
| `output/DQ_Issues.csv` | Each row that failed a check |
| `output/Change_Log.csv` | Before and after of each value changed in cleanup |
| `prepare_inputs.py` | How `data/` was extracted from the assignment document. Not needed to run the notebook |

## Load file format
Comma-separated, UTF-8, header row, values containing commas wrapped in quotes. Load all columns as **text**: opening and re-saving the file in Excel removes leading zeros.

Assumptions and open questions for the business are in section 9 of the notebook.
