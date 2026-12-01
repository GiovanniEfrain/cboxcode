#%matplotlib inline

import asyncio
from encodings.punycode import T
import io
import requests

import matplotlib as mpl
import numpy as np
import pandas as pd  

import Files as fl

import Chart as ch
import Map as ma 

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

async def main():

    try:

        UrlMap = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/world_countries.json'

        URL = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/Canada.xlsx'
        # piplite.install(['openpyxl===3.0.9']) #  (formerly **xlrd**), a module that *pandas* requires to read Excel files.
        df_can = await from_Openpyxl(URL, sheet_name='Canada by Citizenship') 
        # geo = await MapInfo(UrlMap)

        # Basic information about the dataset
        df_can.head()
        df_can.tail()

        await infoDF(df_can)
        await basicDF(df_can)

        fl.files()

        # ask_choice(df_can, geo)
        #Window()
    
    except Exception as e:
        print("Error:", e)

async def infoDF(df: pd.DataFrame) -> None:
    try: 
        """Prints basic information about the DataFrame."""
        print("DataFrame Info:")
        print(df.info())
        print("\nDataFrame Shape:", df.shape)
        #print("\nColumn Headers:", df.columns.tolist())
        #print("\nIndex:", df.index.tolist())
        #print("\nMissing Values:\n", df.isnull().sum())
        #print("\nDescriptive Statistics:\n", df.describe())
        await asyncio.sleep(2)    
    except Exception as e:
        print("Error in infoDf:", e)

async def basicDF(df: pd.DataFrame) -> None:

    try:
        # Modify the DataFrame to make it easier to work with
        df.drop(['AREA', 'REG', 'DEV', 'Type', 'Coverage'], axis=1, inplace=True)
        df.rename(columns={'OdName':'Country', 'AreaName': 'Continent', 'RegName': 'Region'}, inplace=True)
        df.reset_index(drop=True, inplace=True)
        print(" *** Modified DataFrame:", df.head())
        # Consistency: Verify that all column labels are of type string
        df.columns = list(map(str, df.columns))
        #print(" *** DFColumns:", df.columns)
        # Add Column         
        all(isinstance(column, str) for column in df.columns)
        #df.set_index('Country', inplace=True)
        df['Total'] = df.select_dtypes(include=np.number).sum(axis=1) # type: ignore
        #print(' *** DFshape:', df.shape)
        #print(' *** DFcolumns:', df.columns)
        dataSchema(df)
        await asyncio.sleep(2)
    except Exception as e:
        print("Error in basicDF:", e)

def dataSchema(df: pd.DataFrame): 
    # Split, records ... 
    try:
        schema = { df.col: str(dtype) for df.col, dtype in df.dtypes.items() }
        schema_df = pd.DataFrame(list(schema.items()), columns=['column', 'dtype'])
        s = df.to_json('split.json',orient='index', indent=2)
        #schema_df.to_csv('fileDF.json', sep='\t', index=False)
        #with open('fileDF.json', 'w') as f:
        #    json.dump(schema, f, indent=2)
    except Exception as e: 
        print("Error file: ", e)

async def MapInfo(URL: str) -> map:
    try: 
        resp = requests.get(URL, timeout=30)
        data = io.BytesIO((await resp.arrayBuffer()).to_py())
        #data = io.BytesIO(response.content)  # Use response.content to get the raw bytes #text = io.BytesIO(response.arrayBuffer()).to_py()

        world_geo = json.load(data)
        return world_geo
    except Exception as e:
        print(" WOLRD GEO - ")    

def opcChart(df, opc: int, geo: any):    
    
    country = "Japan"    
    countries = ['Japan', 'Jordan'] 
    years = list(map(str, range(1980, 2014)))

    # yearsRange = list(map(str, range(yearI, yearE)))
    match opc:
        case 1: ch.LinePlot(df, years, country) 
            # Tendencias sobre el tiempo (series de puntos a traves del tiempo)
        case 2: ch.AreaPlot(df, years, countries) # TOP 
            # Totales acomulados basdado en numero/porcentaje sobre el tiempo 
        case 3: ch.BarPlot(df) # TOP - countries 
            # Comparar categorias  
        case 4: ch.HistogramPlot(df, years, country) # Top - year 
            # Frecuencias de distribucion de una variable numerica 
        case 5: ch.BoxPlot(df, years, countries)
            # Estadisticamente representa distribucion de datos es 5 dimensiones  
        case 6: ch.ScatterPlot(df, years, countries)
            # Identificar Correlacion entre dos varaibles 
        case 7: ch.PiePlot(df)
        case 8: ch.Waffle(df, countries)
        case 77: ma.Map(df, geo)
            #  ----------------------------------------------------------------------   
        case _: ch.PiePlot(df) # TOP - 
            # Stadistical based on numeric/porcent segments 

def ask_choice(df, geo):
    try:
        def ask_again(arg) -> bool:
            r = int(input(arg))
            while True:
                if r == 1:
                    return True 
                if r == 0 | r != 1:
                    return False
        while True:
            print("\n 1.-Line 2.-Area 3.-Bar 4.-Histogram 5.-Box 6.-Scatter 7.-Pie 8.-Waffle")
            opc = int(input('Enter the OPC grahp: '), 0)
            opcChart(df, opc, geo)
            if not ask_again("Again ? 1 = YES 0 = NO  "):
                print("Existing loop")
                break    
    except Exception as e:
        print(" Error -> ", e)

asyncio.run(main())