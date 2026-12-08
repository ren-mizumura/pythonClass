# 実行するには以下のコマンドを実行し、サーバーを立てる
# (※立てられるサーバーはパブリックネットワークに公開されるので実行時に出るアラートはキャンセルにする)
# python -m streamlit run <実行したいPythonファイルへのパス>
import streamlit as st
 
st.title('Hello Python')
st.write('text')
st.write('# markdown記法も使える！') # マークダウンで書ける
st.write('Hello, *World!* :sunglasses:') # 絵文字も使える


import plotly.graph_objects as go

animals = ['giraffes', 'orangutans', 'monkeys']
populations = [20, 14, 23]

fig = go.Figure(data=[go.Bar(x=animals, y=populations)])

fig.update_layout(
    xaxis = dict(
        tickangle = 0,
        title_text = "Animal",
        title_font = {"size": 20},
        title_standoff = 25),
    yaxis = dict(
        title_text = "Populations",
        title_standoff = 25),
    title ='Title')

# streatlimで表示するために
st.plotly_chart(fig, use_container_width=True)