# Metodologia de Projeto

Use CRISP-DM as the main project backbone, with emphasis on business understanding and data analytics.

## 1. Business Understanding

Always define:

- Business context
- Business pain
- Decision to be supported
- Stakeholders
- Business goal
- Analytical goal
- Initial hypotheses
- Success metric

Useful distinction:

- Business goal: what the company wants to improve.
- Analytical goal: what the analysis must measure, explain, predict, or compare.

Example:

- Business goal: reduce customer churn in a digital bank.
- Analytical goal: identify customer behaviors associated with churn and estimate risk groups.

## 2. Data Understanding

Always inspect:

- Rows and columns
- Column types
- Missing values
- Duplicates
- Basic descriptive statistics
- Categorical distributions
- Outliers
- Target variable behavior, when applicable

## 3. Data Preparation

Teach preparation carefully:

- Rename columns only when it improves readability.
- Convert dates.
- Treat missing values with a stated reason.
- Create business features.
- Avoid changing data without documenting why.

## 4. Exploratory Data Analysis

EDA must answer business questions, not only generate charts.

For each chart or table, ask:

- What changed?
- Who is affected?
- How big is the effect?
- Does it support a decision?
- What should the business do next?

## 5. Modeling and Experimentation

Introduce only after EDA foundations:

- Linear regression for numeric outcomes.
- Logistic regression or classification later when useful.
- A/B testing when there is a treatment/control question.
- Hypothesis testing when comparing groups.

## 6. Communication

Every project should end with:

- Executive summary
- 3 to 5 key insights
- Business recommendations
- Limitations
- Next analyses
