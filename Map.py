import folium

import numpy as np
import pandas as pd

def Map(df: pd.DataFrame, world_geo): 

    try: 
        # create a numpy array of length 6 and has linear spacing from the minimum total immigration to the maximum total immigration
        threshold_scale = np.linspace(df['Total'].min(),
                              df['Total'].max(),
                              6, dtype=int)
        threshold_scale = threshold_scale.tolist() # change the numpy array to a list
        threshold_scale[-1] = threshold_scale[-1] + 1 # make sure that the last value of the list is greater than the maximum immigration

        # let Folium determine the scale.
        world_map = folium.Map(location=[0, 0], zoom_start=4, titles='Stamen Torner')
        
        world_map.choropleth(
            geo_data=world_geo,
            data=df,
            columns=['Country', 'Total'],
            key_on='feature.properties.name',
            threshold_scale=threshold_scale,
            fill_color='YlOrRd', 
            fill_opacity=0.7, 
            line_opacity=0.2,
            legend_name='Immigration to Canada',
            reset=True,
        )

        world_map

    except Exception as e:
        print("MAP ERROR", e)    

