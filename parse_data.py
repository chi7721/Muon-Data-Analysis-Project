import pandas as pd

def parse_muon_file(filename):
    data_started = False
    counts = []
    pressures = []
    years = []
    months = []
    days = []
    hours = []
    with open(filename) as f:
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
    return df


df_nc = parse_muon_file('Nagoya2025_NC_v1.txt')
df_cp = parse_muon_file('Nagoya2025_CP_v1.txt')
df_period1_nc = df_nc[(df_nc['month'] < 7) | ((df_nc['month'] == 7) & (df_nc['day'] < 15))]
df_period2_nc = df_nc[(df_nc['month'] > 7) | ((df_nc['month'] == 7) & (df_nc['day'] >= 15))]
df_period2_cp = df_cp[(df_cp['month'] > 7) | ((df_cp['month'] == 7) & (df_cp['day'] >= 15))]