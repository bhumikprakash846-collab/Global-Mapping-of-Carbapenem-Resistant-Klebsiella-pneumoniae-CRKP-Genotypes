import pandas as pd
import plotly.express as px
rec=pd.read_csv(r'C:\Users\bhumi\OneDrive\Desktop\amr project\amrdata.csv')
loc=pd.read_csv(r"C:\Users\bhumi\OneDrive\Desktop\amr project\asts.csv")
rec_loc=pd.merge(rec,loc,on='BioSample')
rec_loc = rec_loc.dropna(subset=['Location'])
rec_loc['Country'] = rec_loc['Location'].str.split(':').str[0]
CARBAPENEM_L=[]
for index,row in rec_loc.iterrows():
    if row['Subclass']=='CARBAPENEM':
        CARBAPENEM_L.append(row)
carbapenem_table=pd.DataFrame(CARBAPENEM_L)
print(carbapenem_table)
iso_mapping = {
    'Pakistan': 'PAK',
    'USA': 'USA',
    'Tunisia': 'TUN',
    'Brazil': 'BRA',
    'Viet Nam': 'VNM',
    'Portugal': 'PRT',
    'Italy': 'ITA',
    'Thailand': 'THA',
    'Kenya': 'KEN',
    'Jordan': 'JOR',
    'Turkey': 'TUR',
    'Sweden': 'SWE'
}
country=carbapenem_table['Location'].value_counts().reset_index()
country.columns=['Country','Gene_Count']
country['ISO_Code'] = country['Country'].map(iso_mapping)
print(country.head())
map= px.choropleth(country, 
                    locations="ISO_Code", # Use the 3-letter code column
                    locationmode='ISO-3',   # Tell Plotly to expect ISO-3
                    color="Gene_Count",
                    hover_name="Country",   # Show the full name when hovering
                    title="Global Hotspots of Carbapenem-Resistant Klebsiella Genes",
                    color_continuous_scale="Reds")

map.show()
