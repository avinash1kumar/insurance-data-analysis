
# Insurance Data Analysis & Exploratory Data Analysis (EDA)

## 📌 Project Overview

This project focuses on exploring and analysing an insurance dataset using Python. The main objective is to understand the distribution of patient information and investigate the relationships between different patient attributes and insurance claim amounts.

Exploratory Data Analysis (EDA) techniques are used to identify patterns, trends, correlations and insights from the dataset.

## 🎯 Project Objectives

- Understand the structure and characteristics of the insurance dataset.
- Identify and handle missing values.
- Analyse numerical and categorical variables.
- Detect and investigate potential outliers.
- Explore relationships between patient attributes and insurance claim amounts.
- Identify important patterns using statistical methods and visualisations.

## 📂 Dataset Description

The dataset contains 1,340 patient records with information about:

| Column        | Description            |
| ------------- | ---------------------- |
| age           | Age of the patient     |
| gender        | Gender of the patient  |
| bmi           | Body Mass Index        |
| bloodpressure | Blood pressure value   |
| diabetic      | Diabetes status        |
| children      | Number of children     |
| smoker        | Smoking status         |
| region        | Residential region     |
| claim         | Insurance claim amount |

## 🛠️ Technologies & Libraries Used

- **Python** – Programming language
- **Pandas** – Data manipulation and analysis
- **NumPy** – Numerical operations
- **Matplotlib** – Data visualisation
- **Seaborn** – Statistical visualisation
- **SciPy** – Statistical testing
- **Jupyter Notebook** – Interactive analysis environment

## 🔍 Analysis Performed

### 1. Data Inspection and Cleaning

- Examined dataset structure, data types and statistical summaries.
- Checked for missing values and duplicate records.
- Handled missing values using appropriate imputation techniques.
- Investigated potential outliers using the IQR method.

### 2. Univariate Analysis

Analysed individual variables using:

- Histograms
- Box plots
- Count plots
- Pie charts
- Descriptive statistics

### 3. Bivariate Analysis

Investigated relationships between variables, including:

- Age vs Claim
- BMI vs Claim
- Blood Pressure vs Claim
- Diabetes vs Claim
- Smoking Status vs Claim
- Region vs Claim
- Gender vs Claim
- Number of Children vs Claim

### 4. Multivariate Analysis

Explored relationships among multiple variables, including:

- BMI and Claim by Smoking Status.
- Age and Claim by Smoking Status.
- Blood Pressure and Claim by Smoking Status.
- Blood Pressure and Claim by Diabetes Status.

### 5. Feature Engineering

Created additional features to support analysis:

- BMI Categories
- Claim Groups

## 📊 Key Findings

1. Blood pressure showed a moderate positive correlation with insurance claim amount (Pearson correlation: 0.5313).
2. BMI showed a weak positive correlation with claim amount (Pearson correlation: 0.1974).
3. Age showed a negligible linear correlation with claim amount (Pearson correlation: -0.0278).
4. Number of children showed a negligible linear correlation with claim amount (Pearson correlation: 0.0692).
5. Smoking status showed a notable association with claim groups. Smokers represented approximately 93.83% of patients in the above-30,000 claim group.
6. The Northeast region had the highest average claim amount among the four regions.

## ⚙️ How to Run the Project

1. Clone this repository:

```Shell
git clone <https://github.com/avinash1kumar/insurance-data-analysis.git>
```

2. Navigate to the project directory:

```Shell
cd insurance-data-analysis
```

3. Install the required libraries:

```Shell
pip install -r requirements.txt
```

4. Open Jupyter Notebook:

```Shell
jupyter notebook
```

5. Open `Insurance_EDA.ipynb` and run the cells.

Make sure the dataset is available at the file path specified in the notebook.

## 📁 Project Structure

```text
insurance-data-analysis/
├── files/
│   └── insurance_data.csv
├── Insurance_EDA.ipynb
├── requirements.txt
└── README.md
```

## 📝 Conclusion

This project provided practical experience in data cleaning, exploratory data analysis, statistical analysis, feature engineering and data visualisation.

The analysis helped identify patterns and associations between patient characteristics and insurance claim amounts.

The findings are based on the available dataset and do not establish causal relationships.

## 👨‍💻 Author

Avinash Kumar

**Project:** Insurance Data Analysis & Exploratory Data Analysis


## 📊 Project Visualizations

The following visualizations highlight important patterns,
distributions, and relationships found during the analysis.

### 1. BMI vs Claim
![BMI vs Claim](./files/bmi_vs_claim.png)

### 2. Claim Distribution
![Claim Distribution](./files/claim_vs_density.png)

### 3. Dataset Overview
![Dataset Overview](./files/head_tail.png)

### 4. Outlier Detection
![Outlier Detection](./files/outliers.png)

