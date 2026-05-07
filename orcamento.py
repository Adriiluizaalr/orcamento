import streamlit as st
st.title('Calculadora de orçamentos para PC')

orcamento_total = st.number_input('Orçamento total: ', min_value = 0, value = 5000)

processador = st.number_input('Processador: ', min_value = 0, value = 0)
placa_de_video = st.number_input('Placa de video: ', min_value = 0, value = 0)
ram = st.number_input('RAM: ', min_value = 0, value = 0)
placa_mae = st.number_input('Placa-mãe: ', min_value = 0, value = 0)
armazenamento = st.number_input('Armazenamento (SSD/HD): ', min_value = 0, value = 0)
fonte = st.number_input('Fonte: ', min_value = 0, value = 0)
gabinete = st.number_input('Gabinete: ', min_value = 0, value = 0)
cooler = st.number_input('cooler: ', min_value = 0, value = 0)
monitor = st.number_input('monitor: ', min_value = 0, value = 0)
teclado_e_mouse = st.number_input('teclado_e_mouse: ', min_value = 0, value = 0)
sistema_operacional = st.number_input('sistema_operacional: ', min_value = 0, value = 0)
outros_perifericos = st.number_input('outros_beneficios: ', min_value = 0, value = 0)

if st.button ('Calcular Orçamento'):
    total_pecas = processador + placa_de_video + ram + placa_mae + armazenamento + fonte + gabinete + cooler + monitor + teclado_e_mouse + sistema_operacional + outros_perifericos
    sobra = orcamento_total - total_pecas

    if total_pecas > orcamento_total:
        st.error(f'Orçamento estourado, voce passou: R$ {sobra}')
    else:
        st.success(f'Orçamento ok, sobra: R$ {sobra}')

