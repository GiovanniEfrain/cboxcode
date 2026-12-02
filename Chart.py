import matplotlib.pyplot as plot
from matplotlib.patches import Patch

import numpy as np
import pandas as pd
import seaborn as sns

# def Criteria()

def LinePlot(df: pd.DataFrame, years: list[str], country: str) -> None:
    try:
        # fila = index = nacion ---> DF (validar si fila esta vacio)
        country_row = df.loc[df['Country'] == country]
        if country_row.empty:
            raise ValueError(f"Country '{country}' was not found")
        # años = count y while y < length solo si se encuentra y en la columna(index) ( validar si existe algun error )
        available_years = [year for year in years if year in df.columns]
        if not available_years:
            raise ValueError("None of the requested years are present in the DataFrame")
        # valores = numerico(fila.porIndex[index][datoDisponible], valor de error )
        values = pd.to_numeric(country_row.iloc[0][available_years], errors='coerce')
        #  año = count Y while Y se encuentre dentro del array 
        numeric_years = [int(year) for year in available_years]

        plot.plot(numeric_years, values, marker='o', linewidth=2)
        plot.title(
            f"Immigration trend for {country} to Canada "
            f"from {numeric_years[0]} to {numeric_years[-1]}"
        )
        plot.ylabel("Number of immigrants")
        plot.xlabel("Year")
        plot.grid(True, alpha=0.3)
        plot.tight_layout()
        plot.show()
    except Exception as e:
        print("Error: LinePlot failed -> ", e)

def AreaPlot(df: pd.DataFrame, years: list[str], countries: list[str] ) -> None: # type: ignore

    try:
        # naciones = [ WHILE 'country'].solo si se encuentra en lista THEN copia
        countries_row = df.loc[ df['Country'].isin(countries)]
        if countries_row.empty:
            raise ValueError(" Countries not found or mistake", countries)            
        # Map of columns 
        years_columns = { str(column): column for column in df.columns }
        # Iterate all year & just accept the columns in DF with the same year  
        available_years = [ str(year) for year in years if str(year) in df.columns ]
        # VALUES = Countries with index 'Country' [ MapColumns[year] for year in AvailableYears ]
        values = countries_row.set_index('Country')[
            [years_columns[year] for year in available_years]
        ].apply(pd.to_numeric, errors='coerce').transpose() # Apply to numeric convert & 
        # 
        values.index = [ int(year) for year in available_years]
        values.index.name = 'Year'

        values.plot(kind='area', stacked = True, figsize = (12, 7) )
        plot.title('titulo')
        plot.ylabel('Immigrants')
        plot.xlabel('Years')
        plot.show()
    except Exception as e:
        print("Error: AreaPlot failed -> ", e)    

def BarPlot(df: pd.DataFrame) -> None:   # pyright: ignore[reportInvalidTypeForm]
    
    try:

        df = df.set_index('Country')    
        df['Total'].head(12).plot(kind='bar', figsize=(10, 6), color='orange', 
            rot=45, fontsize=10, width=0.8, linewidth=1.2, alpha=0.8 )
        plot.title('Top 12 Countries by Total Immigration to Canada from 1980 - 2013')
        plot.ylabel('Number of Immigrants')
        plot.xlabel('Countries')
        
        plot.annotate(
            'Highest Point',  # Text to display
            xy=(0, df['Total'].head(12).values[0]),  # Point to annotate
            ha = 'left',  # Horizontal alignment of the text
            va = 'bottom'  # Vertical alignment of the text            
        )
        plot.show()
    except Exception as e:
        print("Error: BarPlot failed -> ", e)

def HistogramPlot(df: pd.DataFrame, years: list[str], country: str) -> None:
    try:
        country_rows = df.loc[df['Country'] == country]
        if country_rows.empty:
            raise ValueError(f"Country '{country}' was not found")

        year_columns = {str(column): column for column in df.columns}
        available_years = [
            str(year) for year in years if str(year) in year_columns
        ]
        if not available_years:
            raise ValueError("None of the requested years are present in the DataFrame")

        immigrants = pd.to_numeric(
            country_rows.iloc[0][[year_columns[year] for year in available_years]],
            errors='coerce'
        ).dropna()
        if immigrants.empty:
            raise ValueError(f"No numeric immigration data found for '{country}'")

        _, bin_edges = np.histogram(immigrants)
        immigrants.plot(
            kind='hist',
            bins=bin_edges,
            figsize=(10, 6),
            color='steelblue',
            edgecolor='white',
        )
        plot.title(
            f"Immigration distribution for {country} "
            f"({available_years[0]}-{available_years[-1]})"
        )
        plot.ylabel('Frecuencia')
        plot.xlabel(' --- ')
        plot.grid(axis='y', alpha=0.3)
        plot.tight_layout()
        plot.show()
    except Exception as e:
        print("Error: HistogramPlot failed -> ", e)

def PiePlot(df: pd.DataFrame) -> None: # pyright: ignore[reportInvalidTypeForm]

    try:
        # Map required collumns
        required_columns = {'Continent', 'Total'}

        missing_columns = required_columns.difference(df.columns)
        if missing_columns:
            raise ValueError(
                f"Missing required columns: {', '.join(sorted(missing_columns))}"
            )
        # Total to numeric and Continent_Total GROUP BY Column_Contienent wiht SUM() and save it in a variable then
        # Obtein the total of continents   
        totals = pd.to_numeric(df['Total'], errors='coerce')
        continent_totals = totals.groupby(df['Continent']).sum()
        continent_totals = continent_totals[continent_totals > 0]
        if continent_totals.empty:
            raise ValueError("No positive immigration totals found by continent")

        continent_totals.plot(
            kind='pie', figsize=(10, 7), autopct='%.1f%%',
            startangle=90, shadow=True, ylabel='',
        )

        plot.title('Total Immigration to Canada by Continent')
        plot.axis('equal')
        plot.tight_layout()
        plot.show()      
    except Exception as e:
        print("Error: PiePlot failed -> ", e)    

def BoxPlot(df: pd.DataFrame, years: list[str], countries: list[str]) -> None: # pyright: ignore[reportInvalidTypeForm]
    try:
        if 'Country' not in df.columns:
            raise ValueError("The DataFrame must contain a 'Country' column")
        if len(countries) != 2:
            raise ValueError("Select exactly two countries")

        year_columns = {str(column): column for column in df.columns}
        available_years = [
            str(year) for year in years if str(year) in year_columns
        ]
        if not available_years:
            raise ValueError("None of the requested years are present in the DataFrame")

        country_rows = df[df['Country'].isin(countries)].set_index('Country')
        missing_countries = [
            country for country in countries if country not in country_rows.index
        ]
        if missing_countries:
            raise ValueError(f"Countries not found: {', '.join(missing_countries)}")

        values = country_rows.loc[countries, [
            year_columns[year] for year in available_years
        ]].apply(pd.to_numeric, errors='coerce').transpose()
        values = values.dropna(axis=1, how='all')
        if values.empty or values.shape[1] == 0:
            raise ValueError("No numeric immigration data found for the selected countries")

        ax = values.plot(kind='box', figsize=(10, 6))
        ax.set_title(
            f"Immigrant Counts for {countries[0]} and {countries[1]} "
            f"({available_years[0]}-{available_years[-1]})"
        )
        ax.set_ylabel("Number of Immigrants")
        ax.set_xlabel("Country")
        plot.xticks(rotation=45, ha='right')
        plot.tight_layout()
        plot.show()
    except Exception as e:
        print("Error: BoxPlot failed -> ", e)

def ScatterPlot( df: pd.DataFrame, years: list[str], countries: list[str] | None = None ) -> None:
    try:
        if 'Country' not in df.columns:
            raise ValueError("The DataFrame must contain a 'Country' column")

        selected_countries = countries or ['Denmark', 'Norway', 'Sweden']
        year_columns = {str(column): column for column in df.columns}
        available_years = [ str(year) for year in years if str(year) in year_columns ] 

        if not available_years:
            raise ValueError("None of the requested years are present in the DataFrame")

        country_rows = df[df['Country'].isin(selected_countries)].set_index('Country')
        missing_countries = [
            country for country in selected_countries
            if country not in country_rows.index
        ]
        if missing_countries:
            raise ValueError(f"Countries not found: {', '.join(missing_countries)}")

        immigration = country_rows.loc[
            selected_countries,
            [year_columns[year] for year in available_years],
        ].apply(pd.to_numeric, errors='coerce')

        df_total = immigration.sum(axis=0).rename_axis('year').reset_index(name='total')
        df_total['year'] = df_total['year'].astype(int)
        df_total = df_total.dropna(subset=['total'])
        if df_total.empty:
            raise ValueError("No numeric immigration data found")

        plot.figure(figsize=(15, 10))
        sns.set_style('whitegrid')
        ax = sns.regplot(
            x='year',
            y='total',
            data=df_total,
            color='green',
            marker='+',
            scatter_kws={'s': 200},
        )
        ax.set(xlabel='Year', ylabel='Number of Immigrants')
        ax.set_title(
            f"Immigration from {', '.join(selected_countries)} "
            f"to Canada ({available_years[0]}-{available_years[-1]})"
        )
        plot.tight_layout()
        plot.show()
    except Exception as e:
        print("Error: ScatterPlot failed -> ", e)

def Waffle(df: pd.DataFrame, countries: list[str]) -> None:
    try:
        required_columns = {'Country', 'Total'}
        missing_columns = required_columns.difference(df.columns)
        if missing_columns:
            raise ValueError(
                f"Missing required columns: {', '.join(sorted(missing_columns))}"
            )
        if not countries:
            raise ValueError("Select at least one country")

        selected_countries = list(dict.fromkeys(countries))
        country_data = df.loc[
            df['Country'].isin(selected_countries), ['Country', 'Total']
        ].copy()
        missing_countries = [
            country for country in selected_countries
            if country not in country_data['Country'].values
        ]
        if missing_countries:
            raise ValueError(f"Countries not found: {', '.join(missing_countries)}")

        country_data['Total'] = pd.to_numeric(country_data['Total'], errors='coerce')
        if country_data['Total'].isna().any():
            raise ValueError("Country immigration totals must be numeric")
        if (country_data['Total'] < 0).any():
            raise ValueError("Country immigration totals cannot be negative")

        totals = (
            country_data.groupby('Country', sort=False)['Total']
            .sum()
            .reindex(selected_countries)
        )
        grand_total = totals.sum()
        if grand_total <= 0:
            raise ValueError("The selected countries have no positive immigration total")

        tile_count = 100
        exact_tiles = totals / grand_total * tile_count
        tile_allocations = exact_tiles.astype(int)
        remaining_tiles = tile_count - int(tile_allocations.sum())
        largest_remainders = (exact_tiles - tile_allocations).sort_values(
            ascending=False, kind='stable'
        )
        for country in largest_remainders.index[:remaining_tiles]:
            tile_allocations.loc[country] += 1

        figure, ax = plot.subplots(figsize=(11, 8))
        colors = plot.get_cmap('tab20')
        tile_index = 0
        legend_handles = []
        for country_index, country in enumerate(selected_countries):
            color = colors(country_index % 20)
            legend_handles.append(Patch(
                facecolor=color,
                label=(
                    f"{country}: {totals.loc[country]:,.0f} "
                    f"({totals.loc[country] / grand_total:.1%})"
                ),
            ))
            for _ in range(int(tile_allocations.loc[country])):
                column = tile_index % 10
                row = 9 - tile_index // 10
                ax.add_patch(plot.Rectangle(
                    (column + 0.05, row + 0.05),
                    0.9,
                    0.9,
                    facecolor=color,
                    edgecolor='white',
                    linewidth=1,
                ))
                tile_index += 1

        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.set_aspect('equal')
        ax.axis('off')
        ax.set_title(f"Immigration to Canada by Country (Total: {grand_total:,.0f})")
        ax.legend(handles=legend_handles, loc='center left', bbox_to_anchor=(1.02, 0.5))
        figure.tight_layout()
        plot.show()
    except Exception as e:
        print("Error: Waffle plot failed -> ", e)
