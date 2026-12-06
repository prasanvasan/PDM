import pandas as pd
import os
from pathlib import Path

path = r'C:\Users\SALE\Downloads\DataSources_property_master_full.xlsx'
print('exists', os.path.exists(path))
print('sheets', pd.ExcelFile(path).sheet_names)
