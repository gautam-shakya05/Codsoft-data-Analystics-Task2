# CodSoft Internship – Task 2
## Exploratory Data Analysis (EDA)

### Project Overview
This project focuses on Exploratory Data Analysis (EDA) using Python. The main objective is to understand the dataset, identify patterns, analyze relationships between variables, and detect unusual values.

### Dataset Information
- Dataset: Sales Data
- Total Records: 16
- Total Columns: 7
- File Format: CSV

### Tools and Libraries Used
- Python
- Pandas
- Matplotlib
- VS Code

### Analysis Performed
1. Loaded and examined the sales dataset.
2. Calculated descriptive statistics.
3. Identified missing values and duplicate records.
4. Performed correlation analysis.
5. Detected outliers using the IQR method.
6. Analyzed product-wise average prices.
7. Analyzed city-wise orders.
8. Created data visualization graphs.

### Key Findings
- Total orders: 16
- Average price: ₹23,250
- Laptop was the most ordered product.
- Laptop had the highest average price (₹45,000).
- Headphones had the lowest average price (₹2,000).
- Bhopal had the highest number of orders (6).
- Two missing values were found in Customer_Name.
- One missing value was found in Quantity.
- One duplicate record was detected.
- No outliers were detected in the numeric columns using the IQR method.

### Output Graphs
- Product-wise Sales
- Sales Distribution

### Project Structure
```text
CodsoftTask2/
│
├── Dataset/
│   └── sales_data.csv
│
├── Output/
│   ├── product_sales.png
│   └── sales_distribution.png
│
├── eda_analysis.py
└── Readme.md
```

### Conclusion
This project helped in understanding the sales dataset through statistical analysis and visualization. It provided useful insights about products, prices, orders, and cities.