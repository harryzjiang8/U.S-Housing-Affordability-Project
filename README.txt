# pic16-project

My project allows users to select a State in the United
States to plot a graph showing the median income in that
state and the median minimum income needed in that state
to buy a regular home.

# Installing Dependencies

```bash
pip install flask
pip install plotly
pip install pandas
```

# How to Run the Project

In the directory that contains the project, run
```python
python app.py
```

# Expected Outputs
After running `app.py`, a url will be created in the
terminal that can be pasted into any browser. Once
pasted, the user will be greeted with a web app that
contains a dropdown menu to select a location for which
the user wants to plot a graph for. Once submitting
their selection, the web app will redirect to a new
page with the graph for the selected location.