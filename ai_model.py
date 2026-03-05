import matplotlib
matplotlib.use('TkAgg')
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from parse_data import parse_muon_file

# Function obtains corrected and uncorrected data as inputs and trains and AI model
def get_cleaned_data(uncorrected, corrected):
    # Organize data and split into Period 1 (Jan 1st - July 14th) and Period 2 (July 15th - Dec 31st)
    df_nc = parse_muon_file(uncorrected)
    df_cp = parse_muon_file(corrected)
    df_period1_nc = df_nc[(df_nc['month'] < 7) | ((df_nc['month'] == 7) & (df_nc['day'] < 15))]
    df_period2_nc = df_nc[(df_nc['month'] > 7) | ((df_nc['month'] == 7) & (df_nc['day'] >= 15))]
    df_period2_cp = df_cp[(df_cp['month'] > 7) | ((df_cp['month'] == 7) & (df_cp['day'] >= 15))]
    # Define x and y values
    x = df_period2_nc[['pressure', 'hour']].values
    y = df_period2_cp['count'].values
    # Split training and testing values
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size = 0.2, random_state = 42
    )
    # Create and test model
    model = LinearRegression()
    model.fit(x_train, y_train)
    y_pred = model.predict(x_test)
    # Evaluate margin of error
    mean_error = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    percent_error = (mean_error / y_test.mean()) * 100
    # Apply model
    x_period1_nc = df_period1_nc[['pressure', 'hour']].values
    predictions = model.predict(x_period1_nc)
    # Set values
    df_period1_nc['corrected_count'] = predictions
    df_period2_cp['corrected_count'] = df_period2_cp['count']
    df_final = pd.concat([df_period1_nc, df_period2_cp], ignore_index = True)
    #Returns final database, AI margin of error, coefficient of determination 2nd period of data, and the trained AI model
    return df_final, percent_error, r2, mean_error, df_period2_nc, model

if __name__ == '__main__':
    df_final, percent_error, r2, mean_error, df_period2_nc, model = get_cleaned_data('Nagoya2025_NC_v1.txt', 'Nagoya2025_CP_v1.txt')
    print(f"Mean Absolute Error: {mean_error:.2f}")
    print(f"R squared score: {r2:.4f}")
    print(f"Percent Error: {percent_error:.2f}%")
    print(len(df_final))
    #Generate 3D visualization
    pressure_range = np.linspace(df_period2_nc['pressure'].min(), df_period2_nc['pressure'].max(), 30)
    hour_range = np.linspace(df_period2_nc['hour'].min(), df_period2_nc['hour'].max(), 30)
    pp, hh = np.meshgrid(pressure_range, hour_range)
    line_pred = model.predict(np.column_stack([pp.ravel(), hh.ravel()]))
    line_pred = line_pred.reshape(pp.shape)
    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    ax.scatter(df_period2_nc['pressure'], df_period2_nc['hour'], df_period2_nc['count'],  s = 1, alpha = 0.4)
    ax.plot_surface(pp, hh, line_pred, alpha=0.4, color='orange')
    ax.set_xlabel('Atmospheric Pressure (hPa)')
    ax.set_zlabel('Muon Count')
    ax.set_ylabel('Hour (UTC)')
    ax.set_title('AI Model: Pressure & Hour vs Muon Count (Period 2 Training Data)')
    fig.savefig('ai_visualization.png', dpi=150)
    plt.show()