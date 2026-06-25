import plotly.express as px


def bmi_category_pie(df):
    fig = px.pie(
        df,
        names="Category",
        title="BMI Category Distribution"
    )
    return fig


def gender_bmi_bar(df):
    avg_bmi = df.groupby(
        "Gender"
    )["BMI"].mean().reset_index()

    fig = px.bar(
        avg_bmi,
        x="Gender",
        y="BMI",
        title="Average BMI by Gender"
    )
    return fig


def bmi_histogram(df):
    fig = px.histogram(
        df,
        x="BMI",
        nbins=10,
        title="BMI Distribution"
    )
    return fig