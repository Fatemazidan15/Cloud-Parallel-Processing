# Cloud Parallel Processing - Retail Analytics Dashboard

A Streamlit dashboard for analysing the Online Retail II dataset.

## Pages
1. Upload Dataset
2. Data Preparation
3. Analytics
4. Job History
5. Performance

## Setup

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Dataset

The dataset is not included in this repository because it is too large for GitHub.
Download **Online Retail II** (UCI Machine Learning Repository) and put it in a `data/` folder:

```
data/online_retail_II.csv
data/online_retail_II.xlsx
```

## Run

```powershell
streamlit run Dashboard.py
```
