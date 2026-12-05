import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = {
    'Name': ['Ali', 'Sara', 'Amine', 'Lina'],
    'Age': [20, 22, 21, 23],
    'Grade': [15, 17, 14, 18]
}

df = pd.DataFrame(data)

print(df)

print("Mean grade:", np.mean(df['Grade']))

sns.barplot(data=df, x='Name', y='Grade')
plt.title('Students Grades')
plt.show()