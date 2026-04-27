import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# wczytanie danych
df = pd.read_csv("dane.csv")

# konwersja daty
df['date'] = pd.to_datetime(df['date'])

# -----------------------------
# 1. Zużycie energii w czasie
# -----------------------------

# podział temperatury na przedziały (np. co 2°C)
df['temp_bin'] = pd.cut(df['T_out'], bins=20)

# średnie zużycie dla każdego przedziału
mean_energy = df.groupby('temp_bin')['Appliances'].mean()

# wykres
plt.figure(figsize=(8,5))
mean_energy.plot()

plt.title("Średnie zużycie energii vs temperatura zewnętrzna")
plt.xlabel("Przedział temperatury")
plt.ylabel("Średnie zużycie energii")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("temp_vs_energia_avg.png")
plt.clf()

# -----------------------------
# 2. zużycie w ciągu doby
# -----------------------------
df['hour'] = df['date'].dt.hour
mean_hour = df.groupby('hour')['Appliances'].mean()

plt.figure(figsize=(8,5))
mean_hour.plot()

plt.title("Średnie zużycie energii w ciągu doby")
plt.xlabel("Godzina")
plt.ylabel("Zużycie energii")

plt.tight_layout()
plt.savefig("energia_godziny.png")
plt.clf()

# -----------------------------
# 3. temperatura miesiące 
# -----------------------------
df['date'] = pd.to_datetime(df['date'])
df['month'] = df['date'].dt.month_name()

mean_energy_month = df.groupby('month')['Appliances'].mean()

# tylko 5 miesięcy
months_order = ['January', 'February', 'March', 'April', 'May']
mean_energy_month = mean_energy_month.reindex(months_order)

plt.figure(figsize=(8,5))
mean_energy_month.plot(kind='bar')

plt.title("Średnie zużycie energii (styczeń–maj)")
plt.xlabel("Miesiąc")
plt.ylabel("Średnie zużycie energii")

plt.xticks(rotation=30)

plt.tight_layout()
plt.savefig("energia_miesiace.png")
plt.clf()

# -----------------------------
# 4. temperatura w dni tygodnia
# -----------------------------
# upewnij się że data jest datetime
df['date'] = pd.to_datetime(df['date'])

# dzień tygodnia
df['day_name'] = df['date'].dt.day_name()

# średnie zużycie energii
mean_energy = df.groupby('day_name')['Appliances'].mean()

# ustaw kolejność dni (żeby nie było losowo)
days_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
mean_energy = mean_energy.reindex(days_order)

# wykres
plt.figure(figsize=(8,5))
mean_energy.plot(kind='bar')

plt.title("Średnie zużycie energii w dniach tygodnia")
plt.xlabel("Dzień tygodnia")
plt.ylabel("Średnie zużycie energii")

plt.xticks(rotation=30)

plt.tight_layout()
plt.savefig("energia_dni_tygodnia.png")
plt.clf()

# -----------------------------
# 5. Temperatury w pomieszczeniach
# -----------------------------
temp_cols = {
    'T1': '1',
    'T2': '2',
    'T3': '3',
    'T4': '4',
    'T5': '5'
}

# wybór i zmiana nazw kolumn
df_temp = df[list(temp_cols.keys())].rename(columns=temp_cols)

# średnie temperatury
means = df_temp.mean()

# wykres
plt.figure(figsize=(8,5))
means.plot(kind='bar')

plt.title("Średnia temperatura w pomieszczeniach")
plt.xlabel("Pomieszczenie")
plt.ylabel("Temperatura [°C]")

plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("srednia_temp.png")

# -----------------------------
# 6. zużycie energii średnia dzienna
# -----------------------------

df['date'] = pd.to_datetime(df['date'])

# ustaw datę jako indeks
df = df.set_index('date')

# średnia dzienna
daily = df['Appliances'].resample('D').mean()

plt.figure(figsize=(10,5))
plt.plot(daily)

plt.title("Średnie dzienne zużycie energii")
plt.xlabel("Data")
plt.ylabel("Zużycie energii")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("energia_dzienna.png")
plt.clf()

# -----------------------------
# 7. zużycie energii a prędkość wiatru
# -----------------------------

df['wind_bin'] = pd.cut(df['Windspeed'], bins=10)
mean_wind = df.groupby('wind_bin')['Appliances'].mean()

plt.figure(figsize=(8,5))
mean_wind.plot()

plt.title("Zużycie energii vs prędkość wiatru")
plt.xlabel("Przedział prędkości wiatru")
plt.ylabel("Średnie zużycie energii")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("wiatr_energia.png")
plt.clf()



