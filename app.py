from flask import Flask, render_template, request
from plotly.io import to_html
import plotly.express as px
import plotly.graph_objects as go
from data.data_processing import dic, dates
from data.income_processing import years, state_incomes
from data.abbreviations import state_abbreviations
from data.cities_dataframe_func import make_city_dataframe

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", states=list(state_abbreviations.keys()))

@app.route("/plot", methods=["GET", "POST"])
def plot():
    # convert state to abbreviation
    state = request.form.get('state')
    state_abbr = state_abbreviations[state]

    # plot the median income needed
    fig1 = px.line(x=dates, y=dic[state_abbr])
    # add median income to the plot
    fig1.add_trace(go.Scatter(x=years, y=state_incomes[state], name="Median income"))
    # label the x and y axis accordingly
    fig1.update_layout(xaxis_title="Years", yaxis_title="US Dollar ($)")
    plot1 = to_html(fig1, full_html=False)

    # plot median income needed per city in state
    city_df = make_city_dataframe(dates, state_abbr)
    fig2 = px.line(city_df, x='Date', y='Income Needed', color='RegionName')
    # add median income
    fig2.add_trace(go.Scatter(x=years, y=state_incomes[state], name="Median income"))
    plot2 = to_html(fig2, full_html=False)

    return render_template('plot.html', state=state ,plot1=plot1, plot2=plot2)


if __name__ == '__main__':
    app.run(debug=True)

