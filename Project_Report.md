# Project Title
**FinTrack: An Interactive Personal Finance and Budgeting Dashboard**

## Abstract
In an increasingly complex economic environment, effective personal financial management is essential for long-term stability and achieving saving goals. This project presents **FinTrack**, a modern, interactive web-based dashboard designed to streamline personal expense tracking and budgeting. Developed using Python, the application leverages the Streamlit framework for rapid UI deployment, Pandas for robust data manipulation, and Plotly Express for rendering highly interactive and responsive visualizations. 

The system allows users to intuitively log daily expenses across predefined categories such as Housing, Food, Transport, and Utilities. In real-time, the dashboard calculates critical Key Performance Indicators (KPIs), including total monthly expenses, current savings compared to monthly income, and a predictive model projecting month-end savings based on current daily spending velocities. To aid in financial analysis, the application provides an interactive pie chart for categorical expense distribution and a temporal bar chart tracking day-to-day spending patterns. By eliminating the friction of manual spreadsheet tracking and providing immediate visual feedback, FinTrack empowers users to make informed, data-driven decisions regarding their personal financial health.

## Project Report

### 1. Introduction
Managing day-to-day finances without a centralized system often leads to overspending and a lack of visibility into financial habits. The objective of this project was to build a clean, accessible, and lightweight application that offers users a clear snapshot of their financial health. 

### 2. Objectives
- **Expense Logging**: Provide a frictionless form to log transaction data securely on the local machine.
- **Financial Visualization**: Create visual aides that highlight spending bottlenecks.
- **Predictive Budgeting**: Calculate projected end-of-month savings based on real-time spending trends.
- **Data Persistence**: Maintain a structured history of transactions locally through auto-generated CSV management.

### 3. Technologies Used
- **Python**: The core programming language used for backend calculations and system logic.
- **Streamlit**: An open-source framework used to rapidly build a responsive frontend web UI integrated with Python.
- **Pandas**: Utilized for structural data manipulation, filtering data by temporal periods (e.g., current month), and aggregating expenses by category.
- **Plotly Express**: A graphing library chosen to replace static PNG generators, allowing for dynamic, interactive, and responsive visualizations where users can hover for exact metrics.

### 4. System Features and Implementation
#### 4.1. Dashboard Interface
The user interface is split into a control sidebar and a main dashboard view. The sidebar handles all user inputs—including the monthly income baseline and logging new specific expense records (Date, Category, Amount, Description). By injecting CSS directly, the Streamlit components display a premium aesthetic.

#### 4.2. KPI Calculation Engine
The application actively filters the dataset for the current month and year. It subtracts the sum of these expenses from the user-defined base monthly income to determine the current savings. Furthermore, it calculates an "Average Daily Expense" rate and extrapolates it across the rest of the total days in the month to offer a highly useful predictive saving metric.

#### 4.3. Interactive Visualizations
The processed historical data is aggregated and graphically represented:
- **Donut Pie Chart**: Visualizes the proportional spending metrics broken down by individual categories to instantly reveal high-spending areas.
- **Time-Series Bar Chart**: Plots spending volume against individual transaction dates to highlight anomalies or periodic spikes in spending.

### 5. Conclusion
**FinTrack** successfully demonstrates how powerful Python data-science frameworks can be integrated to construct practical, everyday utility tools. The project functions as a robust foundational system for personal finance tracking, substituting confusing spreadsheets with an intuitive aesthetic dashboard. Future enhancements could implement extensive database integration (e.g., PostgreSQL), secure multi-user authentication, and receipt-scanning functionality for automated expense entry.
