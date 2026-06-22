import streamlit as st
import requests
from bs4 import BeautifulSoup

st.set_page_config(page_title="Tokyo Toilets", layout="wide")

base_url = 'https://tokyotoilet.jp/en/'

headers = {
    'User-Agent' : 'Mozilla/5.0 (X11; Linux x86_64; rv:149.0) Gecko/20100101 Firefox/149.0' 
}#navigator.userAgent

response = requests.get(base_url, headers=headers)

soup = BeautifulSoup(response.content, 'html.parser')

toilet_section = soup.find('section', id='toilet_list')

toilet_links = []

if toilet_section:
    #encontra as tags <li> dentro da seção (algumas tem left e outras tem right)
    #procura a classe clearfix
    items = toilet_section.find_all('li', class_=lambda x: x and 'clearfix' in x)
    
    for item in items:
        link_tag = item.find('a', href=True)
        if link_tag:
            toilet_links.append(link_tag['href'])

st.title("The Tokyo Toilets")
if len(toilet_links) > 0:
    url_interna = toilet_links[0]
    
    st.subheader(f"Analisando a página interna: {url_interna}")
    
    response_interna = requests.get(url_interna, headers=headers)
    soup_interno = BeautifulSoup(response_interna.content, 'html.parser')
    
    nome_projeto = soup_interno.find('h2')
    localizacao = soup_interno.find('p')
    
    st.markdown("---")
    st.subheader("Dados Extraídos da Página Interna (específica)")
    
    if nome_projeto:
        st.write(f"**Projeto / Arquiteto:** {nome_projeto.text.strip()}")
    else:
        st.write("Não foi possível encontrar a tag do nome do projeto.")
    if localizacao:
        st.write(f"**Localização:** {localizacao.text.strip()}")    
else:
    st.error("Nenhum link foi encontrado na página principal.")

st.markdown("---")

#escolha do usuário
if len(toilet_links) > 0:
    st.sidebar.header("Configurações da Busca")
    
    opcoes_banheiros = [link.split('/')[-2].upper() for link in toilet_links] 
    escolha_usuario = st.sidebar.selectbox("Escolha um banheiro para inspecionar:", opcoes_banheiros)
    
    indice_escolhido = opcoes_banheiros.index(escolha_usuario)
    url_interna = toilet_links[indice_escolhido]
    
    st.subheader(f"Analisando a página interna: {url_interna}")
    
    response_interna = requests.get(url_interna, headers=headers)
    soup_interno = BeautifulSoup(response_interna.content, 'html.parser')
    
    nome_projeto = soup_interno.find('h2')
    localizacao = soup_interno.find('p')
    
    st.subheader("Dados Extraídos da Página Interna")
    
    col1, col2 = st.columns(2)
    with col1:
        if nome_projeto:
            st.metric(label="Projeto / Arquiteto", value=nome_projeto.text.strip())
        else:
            st.warning("Não foi possível encontrar a tag do nome do projeto.")
    with col2:
        if localizacao:
            st.metric(label="Localização", value=localizacao.text.strip())
        else:
            st.warning("Não foi possível encontrar a tag da localização.")        
else:
    st.error("Nenhum link foi encontrado na página principal.")