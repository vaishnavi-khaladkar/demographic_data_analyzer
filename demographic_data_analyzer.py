import pandas as pd

def calculate_demographic_data(print_data=True):
    # Read data
    df = pd.read_csv('adult.data.csv')

    # 1. How many people of each race are represented in this dataset?
    race_count = df['race'].value_counts()

    # 2. What is the average age of men?
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # 3. What is the percentage of people who have a Bachelor's degree?
    total_count = len(df)
    bachelors_count = len(df[df['education'] == 'Bachelors'])
    percentage_bachelors = round(bachelors_count / total_count * 100, 1)

    # 4. Percentage of people with advanced education making >50K
    higher_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    lower_education = ~higher_education

    higher_edu_rich = df[higher_education & (df['salary'] == '>50K')]
    lower_edu_rich = df[lower_education & (df['salary'] == '>50K')]

    percentage_higher_education_rich = round(len(higher_edu_rich) / len(df[higher_education]) * 100, 1)
    percentage_lower_education_rich = round(len(lower_edu_rich) / len(df[lower_education]) * 100, 1)

    # 5. Minimum number of hours worked per week
    min_work_hours = df['hours-per-week'].min()

    # 6. Percentage of people who work minimum hours and earn >50K
    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_min_workers = num_min_workers[num_min_workers['salary'] == '>50K']
    rich_percentage = round(len(rich_min_workers) / len(num_min_workers) * 100, 1)

    # 7. Country with highest percentage of people earning >50K
    country_counts = df['native-country'].value_counts()
    rich_by_country = df[df['salary'] == '>50K']['native-country'].value_counts()
    highest_earning_country = (rich_by_country / country_counts * 100).idxmax()
    highest_earning_country_percentage = round((rich_by_country / country_counts * 100).max(), 1)

    # 8. Most popular occupation for those who earn >50K in India
    india_rich = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = india_rich['occupation'].value_counts().idxmax()

    # Print results (optional)
    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors degrees:", percentage_bachelors)
        print("Percentage with higher education earning >50K:", percentage_higher_education_rich)
        print("Percentage without higher education earning >50K:", percentage_lower_education_rich)
        print("Min work hours:", min_work_hours)
        print("Percentage of rich among those who work minimum hours:", rich_percentage)
        print("Country with highest percentage of rich:", highest_earning_country)
        print("Highest percentage of rich in country:", highest_earning_country_percentage)
        print("Top occupation in India for those earning >50K:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'percentage_higher_education_rich': percentage_higher_education_rich,
        'percentage_lower_education_rich': percentage_lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
