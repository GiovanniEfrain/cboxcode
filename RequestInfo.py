
import matplotlib as mpl
import pandas as pd
import requests
import io

async def from_Openpyxl(url: str, sheet_name: str) -> pd.DataFrame: 
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()  # Raise an error for bad responses (4xx and 5xx)
        text = io.BytesIO(response.content)  # Use response.content to get the raw bytes #text = io.BytesIO(response.arrayBuffer()).to_py()
        mpl.style.use('ggplot') # optional: for ggplot-like style
        print("Matplot version", mpl.__version__)
        df = pd.read_excel(text, engine='openpyxl', sheet_name=sheet_name, skiprows=range(20), skipfooter=2)
        print("Success! xlsx Loaded", df.shape[0], "rows,", df.shape[1], "columns")
        return df
    except Exception as e:
        print("Error: Excel file reading failed -> ", e)