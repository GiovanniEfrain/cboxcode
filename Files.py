import base64
import json 
import csv

import numpy as np
import pandas as pd

def files():
    codeFile.writeFile()
    codeFile.writeJson()
    codeFile.writeTableFile()

class codeFile:
    
    pathJSON = "C:/Users/efrai/OneDrive/Escritorio/cboxcode/Files/outJSON.json"
    pathCVS = "C:/Users/efrai/OneDrive/Escritorio/cboxcode/Files/outCVS.cvs"
    pathTXT = "C:/Users/efrai/OneDrive/Escritorio/cboxcode/Files/outTXT.txt"

    json = {
        'titulo': 'Python DC',
        'descripcion': 'Archivos se pueden escribir para ...',
        'investigacion': {
            'lineas': [ 'Linea 1', 'Linea 2', 'Linea 3' ],
            'descripcion': [ 'Descripcion', 'Peliculas', 'Movies'],
        },
        'img': ''
    }

    txt = " Texto TEST"

    arrayTable = [ 
        ['modes', 'json','txt', 'csv'],
        ['write -w', 'x', 'x', '0'],
        ['add -a', '0', '0', '0']
    ] 

    dtf1 = [[ 10, 12, 11 ],[ 11, 18, 11 ]]   
    dtf2 = [ [10, 11], [11, 10], [11, 11] ]

    def __init__(self):
        self.writeJson
        self.writeFile

    def dtfr0(dtf1, dtf2):
        try: 
            #result = np.dot(dtf1, dtf2)
            #codeFile.writeTableFile(result)
            print("Data frame results in a file")
        except Exception as e:
            print("")

    def existFile(): 
        try:
            if FileExistsError == False:
                print("")
        except Exception as e:
            print("")     
        
    def writeFile(path = pathTXT, txt = txt): 
        try:
            with open(path, "w") as file:
                file.write(txt)
        except FileExistsError as e:
            print("Writing File Error: ", e)

    def writeJson(path = pathJSON, jsonArg = json):
        try:
            with open(path, "w") as file:
                json.dump(jsonArg, file) #.intent(3)
        except FileExistsError as e:
            print("Error json file", e)    
    
    def appendImgToFile(): 
        try: 
            with open() as file:
                print("")
        except FileExistsError as e:    
            print("File -->", e)

    def writeTableFile(path = pathTXT, table = arrayTable):
        try: 
            with open(path, 'w') as file:
                writer = csv.writer(file)
                for row in table:
                    writer.writerow(row)    
        except FileExistsError as e:    
            print("")
             
    def getImgBase64(img_file):
        try: 
            base64_text = base64.b64encode(img_file.read()).decode("utf-8")
            return base64_text
        except FileExistsError as e:
            print("Error File" , e)

    def setImgBase64TXT():
        try: 
            print(" ")
        except FileExistsError as e:
            print("error")                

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