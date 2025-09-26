import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    'Month': ['Jan', 'Feb', 'Mar', 'Apr'],
    'Sales': [200, 220, 250, 270]
})

fig = px.bar(df, x = 'Month', y = 'Sales', title = 'Monthly Sales')
fig.show()