import pandas as pd

# Load the CSV file from the parent directory
file_path = '../youtube_filtered.csv'

try:
    df = pd.read_csv(file_path)
    print(f"Successfully loaded {file_path}")
    print(f"Dataset contains {len(df)} rows and {len(df.columns)} columns")
except FileNotFoundError:
    print(f"Error: File not found at {file_path}")
    exit(1)
except Exception as e:
    print(f"Error loading file: {e}")
    exit(1)

# Check if the required columns exist
missing_columns = []
for column in ['brand_rollup', 'channel_name']:
    if column not in df.columns:
        missing_columns.append(column)

if missing_columns:
    print(f"Error: The following columns are missing: {', '.join(missing_columns)}")
    print(f"Available columns: {', '.join(df.columns)}")
    exit(1)

# Get distinct values
brand_values = sorted(df['brand_rollup'].unique())
channel_values = sorted(df['channel_name'].unique())

# Write brand values to file, one per line
with open('brand_values.txt', 'w', encoding='utf-8') as f:
    for brand in brand_values:
        f.write(f"{brand}\n")

# Write channel values to file, one per line
with open('channel_values.txt', 'w', encoding='utf-8') as f:
    for channel in channel_values:
        f.write(f"{channel}\n")

print(f"Wrote {len(brand_values)} unique brand values to 'brand_values.txt'")
print(f"Wrote {len(channel_values)} unique channel values to 'channel_values.txt'")
