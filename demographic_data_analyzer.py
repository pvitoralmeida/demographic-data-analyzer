import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv("./adult.data.csv")

    # How many of each race are represented in this dataset? This should be a Pandas series with race names as the index labels.
    race_count = df['race'].value_counts()

    # What is the average age of men?
    average_age_men = df[df['sex'] == 'Male']['age'].mean().round(1)

    # What is the percentage of people who have a Bachelor's degree?
    count_bachelor = (df['education'] == 'Bachelors').sum()
    total = len(df)
    percentage_bachelors = ((count_bachelor / total) * 100).round(1)

    # What percentage of people with advanced education (`Bachelors`, `Masters`, or `Doctorate`) make more than 50K?
    # What percentage of people without advanced education make more than 50K?

    # with and without `Bachelors`, `Masters`, or `Doctorate`
    count_advanced_education = (df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])).sum()
    higher_education = ((count_advanced_education / total) * 100).round(1)
    lower_education = (100 - higher_education).round(1)

    # percentage with salary >50K
    count_rich_advanced_education = (
        (df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])) &
        (df['salary'] == '>50K')
    ).sum()
    higher_education_rich = ((count_rich_advanced_education / count_advanced_education) * 100).round(1)
    count_rich_lower_education = (
        (~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])) &
        (df['salary'] == '>50K')
    ).sum()
    lower_education_rich = ((count_rich_lower_education / (total - count_advanced_education)) * 100).round(1)

    # What is the minimum number of hours a person works per week (hours-per-week feature)?
    min_work_hours = df['hours-per-week'].min()

    # What percentage of the people who work the minimum number of hours per week have a salary of >50K?
    num_min_workers = (df['hours-per-week'] == 1).sum()

    num_min_rich_workers = (
        (df['hours-per-week'] == 1) &
        (df['salary'] == '>50K')
    ).sum()

    rich_percentage = ((num_min_rich_workers / num_min_workers) * 100).round(2)

    # What country has the highest percentage of people that earn >50K?
    country_earnings = df.groupby('native-country')['salary'].apply(lambda x: (x == '>50K').mean() * 100)

    highest_earning_country = country_earnings.idxmax()
    highest_earning_country_percentage = country_earnings.max().round(1)

    # Identify the most popular occupation for those who earn >50K in India.
    IN = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = IN['occupation'].value_counts().idxmax()

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
