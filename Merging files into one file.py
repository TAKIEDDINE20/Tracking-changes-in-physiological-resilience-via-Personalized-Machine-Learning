# Loop through all subfolders and merge the files into one file
import os
import glob 
import pandas as pd
for subfolder in os.listdir(folder): 

    subfolder_path = os.path.join(folder, subfolder)

    # Skip files and process folders only
    if not os.path.isdir(subfolder_path):
        continue

    # Get all CSV files in this subfolder
    files = glob.glob(os.path.join(subfolder_path, '*.csv'))

    # Exclude previously merged files
    files = [
        f for f in files
        if not f.endswith('_merged.csv')
    ]

    if not files:
        continue

    # Read and merge all CSV files
    df = pd.concat(
        [pd.read_csv(file) for file in files],
        ignore_index=True
    )

    # Remove duplicates
    df = df.drop_duplicates()

    # Save merged file inside the same subfolder
    output_file = os.path.join(
        subfolder_path,
        f'{subfolder.lower().replace(" ", "_")}_merged.csv'
    )

    df.to_csv(output_file, index=False)

    print(f'{subfolder}: merged {len(files)} files - -> {output_file}')