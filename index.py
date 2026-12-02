#%matplotlib inline

import asyncio
from encodings.punycode import T

import numpy as np
import pandas as pd  

import RequestInfo as rq

import Files as fl

import Chart as ch
import Map as ma 

async def main():

    try:

        URL = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/Canada.xlsx'
        # piplite.install(['openpyxl===3.0.9']) #  (formerly **xlrd**), a module that *pandas* requires to read Excel files.
        df_can = await rq.from_Openpyxl(URL, sheet_name='Canada by Citizenship') 
        
        # Basic information about the dataset
        df_can.head()
        df_can.tail()

        await infoDF(df_can)
        await basicDF(df_can)

        fl.files()
        ask_choice(df_can)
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
        #dataSchema(df)
        await asyncio.sleep(2)
    except Exception as e:
        print("Error in basicDF:", e)   

def opcChart(df, opc: int):    
    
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
        case 77: ma.Map(df)
            #  ----------------------------------------------------------------------   
        case _: ch.PiePlot(df) # TOP - 
            # Stadistical based on numeric/porcent segments 

def ask_choice(df):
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
            opcChart(df, opc)
            if not ask_again("Again ? 1 = YES 0 = NO  "):
                print("Existing loop")
                break    
    except Exception as e:
        print(" Error -> ", e)

asyncio.run(main())