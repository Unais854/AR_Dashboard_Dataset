import pandas as pd
import numpy as np

def get_person_data():
    """Get person salary performance for AR visualization"""
    df = pd.read_csv('sales_data.csv')

    # Group and aggregate salary stats
    person_stats = df.groupby('person').agg(
        total_salary=('salary', 'sum'),
        avg_salary=('salary', 'mean'),
        months_recorded=('salary', 'count')
    ).round(2)

    # Construct output dictionary
    return {
        person: {
            'total_salary': int(stats['total_salary']),
            'avg_salary': float(stats['avg_salary']),
            'months_recorded': int(stats['months_recorded']),
            'position': get_ar_position(person)
        }
        for person, stats in person_stats.iterrows()
    }

def get_trend_data(person=None):
    """Get monthly salary trend for AR timeline"""
    df = pd.read_csv('sales_data.csv')
    if person:
        monthly_trends = df[df['person'] == person].groupby('month')['salary'].sum().to_dict()
    else:
        monthly_trends = df.groupby('month')['salary'].sum().to_dict()
    return {str(month): int(salary) for month, salary in monthly_trends.items()}

def get_ar_position(person):
    """Map persons to AR world positions"""
    positions = {
        'Krishna': {'x': 0, 'y': 1, 'z': 2},
        'Daniel': {'x': 0, 'y': 1, 'z': -2},
        'Bubhesk': {'x': 2, 'y': 1, 'z': 0},
        'Ali': {'x': -2, 'y': 1, 'z': 0}
    }
    return positions.get(person, {'x': 0, 'y': 1, 'z': 0})

def get_kpis():
    """Get key performance indicators for dashboard"""
    df = pd.read_csv('sales_data.csv')

    total_salary = int(df['salary'].sum())

    # Top performer by total salary
    person_totals = df.groupby('person')['salary'].sum()
    top_person = person_totals.idxmax()

    # Salary growth between last two months
    latest_month = df['month'].max()
    prev_month = latest_month - 1

    current_month_total = df[df['month'] == latest_month]['salary'].sum()
    prev_month_total = df[df['month'] == prev_month]['salary'].sum()

    # Handle division by zero
    if prev_month_total == 0:
        growth_rate = "N/A"
    else:
        growth_rate = f"{((current_month_total - prev_month_total) / prev_month_total * 100):.1f}%"

    return {
        'total_salary': total_salary,
        'top_person': top_person,
        'growth_rate': growth_rate
    }
