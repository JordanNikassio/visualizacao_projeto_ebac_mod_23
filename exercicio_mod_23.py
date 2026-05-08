import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

# Visualização de Dados


df = pd.read_csv(r'...\ecommerce_estatistica.csv')

# Função dos Gráficos

def cria_graficos(df):

    # Histograma

    fig1 = px.histogram(
        df,
        x='Qtd_Vendidos_Cod',
        nbins=30,
        title='Histograma: Quantidade de Produtos Vendidos'
    )

    # Gráfico de Dispersão

    fig2 = px.scatter(
        df,
        x='Marca_Cod',
        y='Temporada_Cod',
        color='Temporada',
        hover_name='Gênero',
        size_max=60,
        title='Dispersão Marcas e Temporadas'
    )

    # Mapa de Calor

    df_corr = df[
        [
            'Marca_Cod',
            'Material_Cod',
            'Temporada_Cod',
            'Qtd_Vendidos_Cod',
            'Marca_Freq',
            'Material_Freq'
        ]
    ].corr()

    fig3 = px.imshow(
        df_corr,
        text_auto=True,
        aspect='auto',
        color_continuous_scale='Viridis',
        title='Heatmap Correlação entre Variáveis'
    )

    # Gráfico de Barra

    df_bar = df['Material_Cod'].value_counts().reset_index()

    df_bar.columns = ['Material', 'Quantidade']

    fig4 = px.bar(
        df_bar,
        x='Material',
        y='Quantidade',
        color='Material',
        barmode='group',
        color_discrete_sequence=px.colors.qualitative.Bold,
        opacity=1,
        title='Divisão de Materiais'
    )

    fig4.update_layout(
        xaxis_title='Material',
        yaxis_title='Quantidade',
        plot_bgcolor='rgba(222, 255, 253, 1)',
        paper_bgcolor='rgba(185, 245, 241, 1)'
    )

    # Gráfico de Pizza

    dados = (
        df.groupby('Marca')['Qtd_Vendidos_Cod']
        .sum()
        .sort_values(ascending=False)
    )

    top_n = 5

    top = dados.head(top_n)

    outros = dados.iloc[top_n:].sum()

    top['Outros'] = outros

    fig5 = px.pie(
        values=top.values,
        names=top.index,
        hole=0.3,
        title='Top 5 Marcas'
    )

    # Mapa de Densidade

    fig6 = px.density_heatmap(
        df,
        x='Nota_MinMax',
        y='Marca_Cod',
        title='Mapa de Densidade de Notas'
    )

    # Gráfico de Regressão

    fig7 = px.scatter(
        df,
        x='Material_Cod',
        y='Nota_MinMax',
        trendline='ols',
        title='Regressão de Nota por Material'
    )

    return fig1, fig2, fig3, fig4, fig5, fig6, fig7


# Criar App

def cria_app(df):

    app = Dash(__name__)

    fig1, fig2, fig3, fig4, fig5, fig6, fig7 = cria_graficos(df)

    app.layout = html.Div([

        html.H1(
            'Dashboard E-commerce',
            style={
                'textAlign': 'center',
                'marginBottom': '30px'
            }
        ),

        dcc.Graph(figure=fig1),
        dcc.Graph(figure=fig2),
        dcc.Graph(figure=fig3),
        dcc.Graph(figure=fig4),
        dcc.Graph(figure=fig5),
        dcc.Graph(figure=fig6),
        dcc.Graph(figure=fig7)

    ])

    return app



# Executar App


if __name__ == '__main__':

    app = cria_app(df)

    app.run(
        debug=True,
        port=8050
    )