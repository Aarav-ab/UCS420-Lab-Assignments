
import numpy as np
import pandas as pd

# Q1 (a)
data = {
    'Employee': ['Amit', 'Neha', 'Raj', 'Priya', 'Karan', 'Heena'],
    'Dept': ['IT', 'IT', 'HR', 'HR', 'Sales', 'Sales'],
    'Salary': [70000, 85000, 60000, 75000, 55000, 65000],
    'Performance': [82, 91, 76, 88, 72, 85]
}

df = pd.DataFrame(data)
print(df)

# Average salary department-wise
avg_salary = df.groupby('Dept')['Salary'].mean()
print(avg_salary)


# (b)
salary_array = np.array(df['Salary'])

total_salary = np.sum(salary_array)
overall_average = np.mean(salary_array)

count = np.sum(salary_array > overall_average)

print("\nB. Total Salary:", total_salary)
print("Overall Average Salary:", overall_average)
print("Employees earning above average:", count)


# (c)
df['Bonus'] = df['Salary'] * 0.10

print("\nC. Employees with Bonus greater than 6500:")
print(df[df['Bonus'] > 6500])


# (d)
max_index = df['Performance'].idxmax()

print("\nD. Highest Performance Employee:")
print(df.loc[max_index, ['Employee', 'Dept', 'Salary', 'Performance']])


# (e)
print("\nE. Second Highest Salary in Each Dept:")

second_highest = df.groupby('Dept').apply(
    lambda x: x.nlargest(2, 'Salary').iloc[-1]
    if len(x) >= 2 else x.iloc[0],
    include_groups=False
)

print(second_highest[['Employee', 'Salary']])
