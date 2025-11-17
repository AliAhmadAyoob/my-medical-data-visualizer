import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv('medical_examination.csv')
print(df)
df.info()

# 2
height_metre = (df.height/100) ** 2
df['BMI'] = df.weight / (df.height/100) ** 2
df['Overweight'] = df['BMI'].apply(lambda x: 1 if x>25 else 0 if x<=25 else 2)

# 3


# 4
def draw_cat_plot():
    df_cat = pd.melt(
            df,
            id_vars=["cardio"],
            value_vars=[
                 "cholesterol", "gluc", "smoke", "alco", "active","Overweight"
            ]
        )
    
    df_cat = df_cat.groupby(['variable','value','cardio']).size().reset_index(name='total')
    
    fig = sns.catplot(data=df_cat,x='variable',y='total',kind='bar',col='cardio',palette='viridis',hue='value').fig
    
    fig.savefig('catplot.png')

# 10
def draw_heat_map():
#     # 11
    df_heat = None

#     # 12
#     corr = None

#     # 13
#     mask = None



#     # 14
    # fig, ax = None

    # 15



    # # 16
    # fig.savefig('heatmap.png')
    # return fig
