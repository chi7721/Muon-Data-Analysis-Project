import pandas as pd

data_started = False
counts = []
pressures = []
years = []
months = []
days = []
hours = []

with open('Nagoya2025_NC_v1.txt') as f:
    for line in f:
        if '******************************************' in line:
            data_started = not data_started
            continue
        if data_started:
            if '-999999' in line:
                continue
            parts = line.split()
            years.append(int(parts[0]))
            months.append(int(parts[1]))
            days.append(int(parts[2]))
            hours.append(int(parts[3]))
            counts.append(int(parts[4]))
            pressures.append(float(parts[-1]))

df = pd.DataFrame({
    'year': years,
    'month': months,
    'day': days,
    'hour': hours,
    'count': counts,
    'pressure': pressures
})

print(df.head())
print(len(df))
        