# Health Insurance Data Analysis & Interactive Dashboard

## 🚀 Live Dashboard

[**Click here to view the Interactive Dashboard**](https://insurance-data-analysis-m5vctpdyfxopuskdvpiywp.streamlit.app/)

## 📌 Project Overview

This project focuses on analysing health insurance data to identify patterns and relationships between customer demographics, health conditions, smoking habits, and insurance claim amounts.

The project consists of two major parts:

1. **Exploratory Data Analysis (EDA):** Data cleaning, statistical analysis, visualization, and feature engineering using Python.
2. **Interactive Dashboard:** An interactive dashboard built with Streamlit and Plotly to explore insurance claim patterns through visualizations and filters.

## 🎯 Project Objectives

- Understand the distribution of insurance claims.
- Analyse the relationship between customer attributes and claim amounts.
- Identify patterns related to smoking habits and health conditions.
- Perform data cleaning and feature engineering.
- Build an interactive dashboard for exploring insurance data.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Jupyter Notebook

## 📂 Project Structure

```text
Task/
│
├── files/
│   ├── insurance_data.csv
│   ├── bmi_vs_claim.png
│   ├── claim_vs_density.png
│   ├── distribution_of_region.png
│   ├── head_tail.png
│   ├── no_of_children_vs_claim.png
│   ├── outliers.png
│   └── output.png
│
├── app.py
├── cleaned_insurance_data.csv
├── Insurance_EDA.ipynb
├── README.md
├── requirements.txt
└── .gitignore
```

## 📊 Exploratory Data Analysis

The EDA process included:

### 1. Data Understanding

- Examined dataset structure and dimensions.
- Identified numerical and categorical variables.
- Checked data types and missing values.

### 2. Data Cleaning

- Handled missing values.
- Checked duplicate records.
- Identified potential outliers.
- Examined data distributions.

### 3. Univariate Analysis

- Analysed individual numerical and categorical variables.
- Used histograms, box plots and count plots.

### 4. Bivariate Analysis

Explored relationships between:

- Age and claim amount.
- BMI and claim amount.
- Blood pressure and claim amount.
- Number of children and claim amount.
- Smoking status and claim amount.
- Gender, region and diabetic status.

### 5. Multivariate Analysis

Explored multiple variables together to identify patterns in insurance claims.

### 6. Feature Engineering

Created additional features to make the dataset more useful for analysis, including BMI categories and claim amount groups.

## 📈 Key Insights

Some important observations from the analysis:

- Age showed almost no linear or rank correlation with claim amount.
- BMI showed a weak positive correlation with claim amount.
- Blood pressure showed a moderate positive correlation with claim amount.
- Number of children showed almost no correlation with claim amount.
- Higher claim groups contained a greater proportion of smokers.
- Regional claim amounts varied across different regions.

**Note:** These findings describe associations in the dataset and do not establish causal relationships.

## 📊 Interactive Streamlit Dashboard

The project includes an interactive dashboard developed using Streamlit and Plotly.

### Dashboard Features

- Key Performance Indicators (KPIs).
- Region-based filtering.
- Smoking-status filtering.
- Total and average claims by region.
- Smoker vs non-smoker claim analysis.
- Claim amount distribution.
- Average claim analysis by age, gender and diabetic status.
- BMI vs claim amount visualization.
- Blood pressure vs claim amount visualization.
- Download filtered data as CSV.

### Dashboard Screenshots

#### 1. Overview

![Home Page](files/home_page.png)

#### 2. Customer Analysis

![Customer Analysis](files/customer_analysis.png)

#### 3. Health Analysis

![Health Analysis](files/health_analysis.png)

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/avinash1kumar/insurance-data-analysis.git
```

### 2. Navigate to the project directory

```bash
cd Task
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser.

## 👨‍💻 Author

Developed as a Data Analytics portfolio project using Python and Streamlit.
