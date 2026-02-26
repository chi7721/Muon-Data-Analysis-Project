import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from ai_model import get_cleaned_data

df_final, percent_error, r2, mean_error = get_cleaned_data('Nagoya2025_NC_v1.txt', 'Nagoya2025_CP_v1.txt')
df_final['flux'] = df_final['corrected_count'] / (36 * 1) # Flux (Muon * m^-2 * h^-1)
df_final['uncertainty'] = np.sqrt(df_final['corrected_count']) / 36
df_final['datetime'] = pd.to_datetime(df_final[['year', 'month', 'day', 'hour']])

plt.figure(figsize=(12, 5)) # Set figure size
plt.plot(df_final['datetime'], df_final['flux'], label = 'Corrected Muon Flux', color = 'steelblue', linewidth = 0.5)
plt.axhline(y = 2.94, color = 'red', linestyle = '--', label = 'Classical Prediction')
plt.axhline(y = df_final['flux'].mean(), color = 'orange', linestyle = '--', label = 'Measured Average Flux')
plt.xlabel('Time')
plt.ylabel('Muon Flux (muons/m²/hour)')
plt.title('Nagoya Station 2025 — Corrected Muon Flux Over Time')
plt.legend() # Show legend
plt.tight_layout() # Prevent clipping
plt.savefig('Flux_Dates.png', dpi=150) # Save as image
plt.show() # Display
measured_avg = df_final['flux'].mean()
factor = measured_avg / 2.94
print(f"Measured average flux: {measured_avg:.2f} muons/m²/hour")
print(f"Classical prediction: 2.94 muons/m²/hour")
print(f"Measured flux is {factor:.0f}x larger than classical prediction")
average_uncertainty = df_final['uncertainty'].mean()
std_flux = df_final['flux'].std() 
print(f"Average Poisson uncertainty: ±{average_uncertainty:.2f} muons/m²/hour")
print(f"Standard deviation of flux: ±{std_flux:.2f} muons/m²/hour")