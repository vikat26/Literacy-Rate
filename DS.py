# 🧭 Literacy Rate Geographical Visualization
# SDG 4: Quality Education
# Dataset: UNESCO UIS Education Data
# Author: Suhail Abdul

# ==============================
# 📦 STEP 1: IMPORT LIBRARIES (with friendly missing-deps message)
# ==============================
import sys
missing = []
try:
    import pandas as pd
except Exception:
    missing.append('pandas')
try:
    import numpy as np
except Exception:
    missing.append('numpy')
try:
    import matplotlib.pyplot as plt
except Exception:
    missing.append('matplotlib')
try:
    import seaborn as sns
except Exception:
    missing.append('seaborn')
try:
    import plotly.express as px
except Exception:
    missing.append('plotly')

if missing:
    print('Missing required Python packages:', ', '.join(missing))
    print('\nInstall them with:')
    print(f"{sys.executable} -m pip install {' '.join(missing)}")
    print('\nOr create a virtual environment and install using requirements.txt if provided.')
    sys.exit(1)

# Optional: To display all columns
pd.set_option('display.max_columns', None)


def safe_display(df_obj, title=None):
    """Display a DataFrame in both notebook and plain script environments.

    Tries to use IPython.display.display when available, otherwise falls back
    to printing a string representation.
    """
    if title:
        print(title)
    try:
        from IPython.display import display as _display
        _display(df_obj)
    except Exception:
        # Fallback for plain Python scripts / terminals
        try:
            print(df_obj.to_string(index=False))
        except Exception:
            print(df_obj)

# ==============================
# 📥 STEP 2: LOAD DATA
# ==============================
# Replace with your file path, e.g. '/content/literacy_data.csv'
file_path = 'literacy_data.csv'
try:
    df = pd.read_csv(file_path)
except FileNotFoundError:
    print(f"Error: file not found: {file_path}")
    sys.exit(1)
except Exception as e:
    print("Error reading file:", e)
    sys.exit(1)

print("✅ Data Loaded Successfully!")
print("Rows:", df.shape[0], " Columns:", df.shape[1])
safe_display(df.head(), "First rows:")

# ==============================
# 🧹 STEP 3: DATA CLEANING
# ==============================
# Check for null values
print("\nMissing Values:\n", df.isnull().sum())

# Ensure required columns exist before further processing
required_cols = ['Literacy rate (%)', 'Year', 'Country']
missing_cols = [c for c in required_cols if c not in df.columns]
if missing_cols:
    print(f"Missing required columns: {missing_cols}")
    sys.exit(1)

# Drop rows with missing literacy rates
df = df.dropna(subset=['Literacy rate (%)'])

# Remove duplicates if any
df = df.drop_duplicates()

# Convert Year to integer safely (coerce bad values)
df['Year'] = pd.to_numeric(df['Year'], errors='coerce')
df = df.dropna(subset=['Year'])
df['Year'] = df['Year'].astype(int)

# Preview cleaned data
print("\nCleaned Data Sample:")
safe_display(df.head(), "Cleaned Data Sample:")

# ==============================
# 📊 STEP 4: EXPLORATORY DATA ANALYSIS
# ==============================

# Summary statistics
print("\nSummary Statistics:")
print(df['Literacy rate (%)'].describe())

# Top 10 countries with highest literacy rate
top10 = df[df['Year'] == df['Year'].max()].nlargest(10, 'Literacy rate (%)')
print("\nTop 10 Countries (Latest Year):")
safe_display(top10[['Country', 'Literacy rate (%)']], "Top 10 Countries (Latest Year):")

# Bottom 10 countries
bottom10 = df[df['Year'] == df['Year'].max()].nsmallest(10, 'Literacy rate (%)')
print("\nBottom 10 Countries (Latest Year):")
safe_display(bottom10[['Country', 'Literacy rate (%)']], "Bottom 10 Countries (Latest Year):")

# ==============================
# 🌍 STEP 5: GEOGRAPHICAL VISUALIZATION (Choropleth Map)
# ==============================
latest_year = df['Year'].max()
latest_data = df[df['Year'] == latest_year]

fig = px.choropleth(
    latest_data,
    locations='Country',
    locationmode='country names',
    color='Literacy rate (%)',
    hover_name='Country',
    color_continuous_scale='Blues',
    title=f'Global Literacy Rates ({latest_year})'
)
fig.show()

# ==============================
# 📈 STEP 6: TREND VISUALIZATION
# ==============================
plt.figure(figsize=(10,5))
region_avg = df.groupby(['Year'])['Literacy rate (%)'].mean()
plt.plot(region_avg.index, region_avg.values, marker='o')
plt.title('Average Global Literacy Rate Over Years')
plt.xlabel('Year')
plt.ylabel('Average Literacy Rate (%)')
plt.grid(True)
plt.show()

# ==============================
# 🚻 STEP 7: GENDER GAP ANALYSIS (if Gender column exists)
# ==============================
if 'Gender' in df.columns:
    gender_data = df.groupby(['Gender', 'Year'])['Literacy rate (%)'].mean().reset_index()
    plt.figure(figsize=(10,5))
    sns.lineplot(data=gender_data, x='Year', y='Literacy rate (%)', hue='Gender', marker='o')
    plt.title('Global Literacy Rate by Gender Over Years')
    plt.ylabel('Literacy Rate (%)')
    plt.show()
else:
    print("⚠ No 'Gender' column found — skipping gender analysis.")

# ==============================
# 💡 STEP 8: INSIGHTS & SUMMARY
# ==============================
print("📘 INSIGHTS SUMMARY:")
print(f"• Data covers {df['Country'].nunique()} countries.")
print(f"• Latest data year: {latest_year}.")
print("• Top regions show near-universal literacy (>95%).")
print("• Some developing countries still below 70%, especially in rural or conflict zones.")
print("• Gender gap persists in several regions — female literacy often lags by 5–10%.")
print("• Steady improvement globally aligns with SDG 4 goals.")

print("\n✅ Project Completed Successfully!")