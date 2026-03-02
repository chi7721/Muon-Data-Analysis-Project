import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from ai_model import get_cleaned_data
from mpl_toolkits.mplot3d import Axes3D

df_final, percent_error, r2, mean_error, _, _ = get_cleaned_data('Nagoya2025_NC_v1.txt', 'Nagoya2025_CP_v1.txt')
df_final['flux'] = df_final['corrected_count'] / (36 * 1) # Flux (Muon * m^-2 * h^-1)
df_final['uncertainty'] = np.sqrt(df_final['corrected_count']) / 36
df_final['datetime'] = pd.to_datetime(df_final[['year', 'month', 'day', 'hour']])
df_final_period1 = df_final[(df_final['month'] < 7) | ((df_final['month'] == 7) & (df_final['day'] < 15))]
df_final_period2 = df_final[(df_final['month'] > 7) | ((df_final['month'] == 7) & (df_final['day'] >= 15))]
df_final_period1 = df_final_period1.copy()
df_final_period2 = df_final_period2.copy()
df_final_period1['combined_uncertainty'] = np.sqrt(((df_final_period1['uncertainty']) ** 2) + (((df_final_period1['flux']) * (percent_error / 100)) ** 2))

plt.figure(figsize=(12, 9)) # Set figure size
plt.rcParams.update({'font.size': 17})
plt.plot(df_final['datetime'], df_final['flux'], label = 'Corrected Muon Flux', color = 'steelblue', linewidth = 0.5)
# plt.axhline(y = 2.94, color = 'red', linestyle = '--', label = 'Classical Prediction')
plt.axhline(y = df_final['flux'].mean(), color = 'orange', linestyle = '--', label = 'Measured Average Flux')
plt.axvline(x = pd.Timestamp('2025-07-15'), color='gray', linestyle='--', label = 'AI / Expert Split')
# Period averages
plt.axhline(y = df_final_period1['flux'].mean(), color='green', linestyle='--', label='Period 1 Average (AI)')
plt.axhline(y = df_final_period2['flux'].mean(), color='red', linestyle='--', label='Period 2 Average (Expert)')
plt.xlabel('Time')
plt.ylabel('Muon Flux (muons/m²/hour)')
plt.title('Nagoya Station 2025 — Corrected Muon Flux Over Time')
plt.legend() # Show legend
plt.tight_layout() # Prevent clipping
plt.savefig('Flux_Dates.png', dpi=150) # Save as image
plt.show() # Display
measured_avg = df_final['flux'].mean()
factor = measured_avg / 0.125
factor_sr = measured_avg / 99290.0
print(f"Measured average flux: {measured_avg:.2f} muons/m²/hour")
print(f"Classical prediction: 0.125 muons/m²/hour")
print(f"Measured flux is {factor:.0f}x larger than classical prediction")
print(f"Measured flux is {factor_sr:.2f}x of SR prediction")
average_uncertainty = df_final['uncertainty'].mean()
std_flux = df_final['flux'].std() 
print(f"Average Poisson uncertainty: ±{average_uncertainty:.2f} muons/m²/hour")
print(f"Standard deviation of flux: ±{std_flux:.2f} muons/m²/hour")
print(f"Period 1 average Poisson uncertainty: ±{df_final_period1['uncertainty'].mean():.2f} muons/m²/hour")
print(f"Period 1 average combined uncertainty: ±{df_final_period1['combined_uncertainty'].mean():.2f} muons/m²/hour")
print(f"Period 2 average Poisson uncertainty: ±{df_final_period2['uncertainty'].mean():.2f} muons/m²/hour")
print(f"Period 1 average flux: {df_final_period1['flux'].mean():.2f} muons/m²/hour")
print(f"Period 2 average flux: {df_final_period2['flux'].mean():.2f} muons/m²/hour")
print(df_final.groupby('month')['flux'].mean().round())