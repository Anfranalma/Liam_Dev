import plotly.express as px

#country = input('Enter the country name:')
countries = ['Honduras','Mexico','Romania','Canada','France','Germany','Finland']
for i in range(len(countries)):
    data = {
        'Country':countries[i],
        'Values':[100]}
    fig = px.choropleth(
        data,
        locations='Country',
        locationmode = 'country names',
        color = 'Values',
        color_continuous_scale = 'Inferno',
        title = f'Country Map Highligthing {countries[i]}')

fig.show()