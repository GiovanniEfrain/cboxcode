import folium
import numpy as np
import pandas as pd

def Map(df: pd.DataFrame): 

    try: 

        political_countries_url = (
            "http://geojson.xyz/naturalearth-3.3.0/ne_50m_admin_0_countries.geojson"
        )

        location = [56.130367, -106.346771]

        # create a numpy array of length 6 and has linear spacing from the minimum total immigration to the maximum total immigration
        threshold_scale = np.linspace(df['Total'].min(),df['Total'].max(),6, dtype=int)
        threshold_scale = threshold_scale.tolist() # change the numpy array to a list
        threshold_scale[-1] = threshold_scale[-1] + 1 # make sure that the last value of the list is greater than the maximum immigration

        # let Folium determine the scale.
        world_map = folium.Map(location, zoom_start=3, titles='Stamen Torner')
        folium.GeoJson(political_countries_url).add_to(world_map)

        folium.Choropleth( geo_data = political_countries_url, data = df, columns = ['Country', 'Total'],
            key_on = 'feature.properties.name',
            threshold_scale = threshold_scale,
            fill_color = 'YlOrRd',
            fill_opacity = 0.6,
            line_opacity = 0.1,
            legend_name = 'Immigration to Canada',
            reset = True    
        ).add_to(world_map)

        folium.LayerControl().add_to(world_map)
        world_map.save('Map.html')

    except Exception as e:
        print("MAP ERROR", e)    

