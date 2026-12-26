# Employee Attrition & Retention Analysis

## Project Overview
This project analyzes employee data to understand the key factors driving turnover and retention. By examining individual attributes, correlation strength, and departmental trends, this analysis provides actionable insights to improve employee satisfaction and reduce attrition.

## Key Questions Addressed
1. **What makes an employee stay?**
   - *Question:* How much do an employee’s attributes—such as age, frequency of business travel, education level, distance from home, and daily rate salary—factor into their attrition and retention rates?
2. **Who leaves most?**
   - *Question:* By categories and departments of employees, which combination has the highest number of leavers so that targeted adjustments can be made to improve retention?

## Key Attributes & Metrics Analyzed
- **Demographics:** Age, Education Field / Level, Marital Status
- **Work Conditions:** Business Travel Frequency, Overtime, Distance from Home
- **Tenure & Engagement:** Total Working Years, Years at Company, Years in Current Role, Years with Current Manager, Job Level, Job Involvement
- **Compensation:** Monthly Income, Stock Option Level, Daily Rate / Salary
- **Organization:** Department, Job Role / Category
- **Target Variable:** Attrition (`Yes`/`No` mapped to `attrition_num` = `1`/`0`)
- **Key Metric:** `leavers_rate` = `(leavers ÷ headcount) × 100` — used alongside raw leaver counts so larger departments do not mask smaller, higher-risk segments.

## Methodology
1. **Data Cleaning & Exploration:** Inspect the dataset for missing values, outliers, data types, and zero-variance columns (e.g., `employeecount`, `standardhours`).
2. **Attribute Correlation Analysis:** Evaluate the statistical relationship between employee attributes and attrition to identify top retention drivers and low-impact features.
3. **Departmental & Categorical Segmentation:** Group employees using `groupby` and `agg` across `department` and key category columns (`educationfield`, `overtime`, `maritalstatus`, `businesstravel`) to compare both raw leaver volume and `leavers_rate`.
4. **Visualization & Recommendations:** Communicate findings through interactive and static visuals and translate hotspots into targeted retention actions.

## Key Findings

### 1. Top Drivers of Attrition (Correlation Analysis)
- **Primary protective drivers (negative correlation with attrition):** Total Working Years (`r = -0.1711`), Job Level (`r = -0.1691`), Years in Current Role (`r = -0.1605`), Monthly Income (`r = -0.1598`), Age (`r = -0.1592`), Years with Current Manager (`r = -0.1562`), Stock Option Level (`r = -0.1371`), Years at Company (`r = -0.1344`), and Job Involvement (`r = -0.1300`).
- **Primary risk driver (positive correlation with attrition):** Business Travel Frequency (`travel_num`, `r = +0.1270`).

### 2. Departmental & Education Hotspots
- **Highest raw number of leavers:** **Research & Development — Life Sciences** (**59 leavers** out of 440 employees, `13.4%` `leavers_rate`).
- **Highest-risk high-volume segments:** **Sales — Marketing** (**35 leavers** / 159, `22.0%` `leavers_rate`) and **Research & Development — Technical Degree** (**20 leavers** / 94, `21.3%` `leavers_rate`).
- **Department summary:** `Research & Development` leads in total exits (**133**, `13.8%`), while `Sales` has the highest overall `leavers_rate` (**92**, `20.6%`), followed by `Human Resources` (**12**, `19.0%`).
- **Education summary:** `Life Sciences` has the most leavers (**89**, `14.7%`), while `Technical Degree` (**32**, `24.2%`) and `Marketing` (**35**, `22.0%`) carry elevated exit rates.
- *Note:* `Human Resources — Technical Degree` shows a `50.0%` `leavers_rate` (**2/4** employees); due to the small sample size, treat it as a watch item rather than a primary budget target.

## Visualizations Built
- **Small-Multiples Heatmaps (Matplotlib / Seaborn):** Side-by-side volume comparisons of `department` paired with `maritalstatus` and `businesstravel` (plus `educationfield`).
- **Treemap & Sunburst Charts (Plotly):** Hierarchical breakdown (`Department → Category`) sizing area/arc by raw leaver count and coloring by `leavers_rate`.
- **Interactive 100% Stacked Horizontal Bar Chart (Plotly):** Compares `Left (leavers_rate %)` vs. `Stayed (%)` sorted highest to lowest, with a dropdown filter to toggle between **Both (`Dept × Education`)**, **Department Only**, and **Education Only**.

## Top 3 Retention Recommendations
1. **Prioritize Sales — Marketing (High volume + high risk):** Review compensation structure, quota pressure, and business travel frequency—since higher travel correlates positively with attrition—while strengthening sales enablement to bring down the `22.0%` `leavers_rate`.
2. **Stabilize early-tenure R&D — Life Sciences & Medical (Largest exit pool):** Because tenure, job level, years in role, and years with current manager are the strongest protective drivers, focus on clearer career progression, internal mobility, and manager check-ins during the first 1–2 years.
3. **Audit Technical Degree hires across R&D and Sales (`24.2%` overall `leavers_rate`):** Benchmark starting pay, stock option eligibility, and onboarding expectations for technical-track roles before attrition compounds across this `132`-person group.

## Getting Started
1. Clone or download this repository.
2. Place your dataset (e.g., `HR-Employee-Attrition.csv`) in the project directory.
3. Install the required Python libraries:
   ```bash
   pip install pandas numpy matplotlib seaborn plotly