import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

# داده‌ی ساختگی
data = pd.Series(np.sin(np.linspace(0, 20, 100)) +
                 np.random.normal(0, 0.2, 100))

model = ARIMA(data, order=(2, 0, 2)).fit()
forecast = model.forecast(10)
plt.plot(range(len(data)), data, label='history')
plt.plot(range(len(data), len(data)+10), forecast, label='forecast')
plt.legend()
plt.show()