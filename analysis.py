import pandas as pd


food_keywords = [
    'pizza', 'biryani', 'chicken', 'samosa', 'maggi',
    'idli', 'bhel', 'choclate', 'ice cream', 'faluda',
    'freanky', 'snack'
]
drinks_keywords = [
    'chai', 'coffee', 'juice', 'coldrink', 'lassi', 'chass'
]
utility_keywords = [
    'wifi','recharge', 'petrol', 'rickshow'
]

def order_weekdays(df:pd.DataFrame)->pd.DataFrame:
    weekday_order = [
    'Monday',
    'Tuesday',
    'Wedneday',
    'Thursday',
    'Friday',
    'Saturday',
    'Sunday'
    ]
    df = df.copy()
    df['day'] = pd.Categorical(df['day'], categories=weekday_order, ordered=True)
    return df

def classify_item(item):
    item = item.lower()
    for word in food_keywords:
        if word in item:
            return 'Food'
    for word in drinks_keywords:
        if word in item:
            return 'Drink'
    for word in utility_keywords:
        if word in item:
            return 'Util'
    return 'Other'

def add_expense_type(df:pd.DataFrame)->pd.DataFrame:
    df = df.copy()
    df['ExpenseType'] = df['Item'].apply(classify_item)
    return df

def load_data(path:str)->pd.DataFrame:
    df = pd.read_csv(path)
    return df


def count_spend_by_day(df:pd.DataFrame):
    return df.groupby('day').size()

def average_spending_by_day(df:pd.DataFrame):
    return df.groupby('day')['Amount'].mean()

def daily_spending_summary(df:pd.DataFrame)->pd.DataFrame:
    count = count_spend_by_day(df)
    average_amount = average_spending_by_day(df)
    summary = pd.concat([count, average_amount], axis=1)
    summary.columns = ['count', 'average_amount']
    return summary

def count_by_day_and_type(df:pd.DataFrame)->pd.DataFrame: 
    return df.groupby(['day', 'ExpenseType']).size().unstack()

def average_by_day_and_type(df:pd.DataFrame)->pd.DataFrame:
    return df.groupby(['day', 'ExpenseType'])['Amount'].mean().unstack()

if __name__ == '__main__':
    df = load_data('myExpenses1.csv')
    df = add_expense_type(df)
    df = order_weekdays(df)
    print(count_spend_by_day(df))
    print(average_spending_by_day(df))
    print(daily_spending_summary(df))
    print(count_by_day_and_type(df))
    print(average_by_day_and_type(df))
    summary = daily_spending_summary(df)
    summary.to_csv('daily_summary.csv')
    count_by_day_and_type(df).to_csv('count_day_type.csv')
    average_by_day_and_type(df).to_csv('average_day_type.csv')