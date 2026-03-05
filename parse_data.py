import pandas as pd
# Parse function, obtains uncorrected data file as input
def parse_muon_file(filename):
    data_started = False
    counts = []
    pressures = []
    years = []
    months = []
    days = []
    hours = []
    # Iterate over lines in file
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
    #Returns pandas dataframe from the file
    return df