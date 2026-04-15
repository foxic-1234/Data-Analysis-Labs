import streamlit as st
import pandas as pd
import os
import plotly.express as px

st.set_page_config(page_title="VHI Data Analysis", layout="wide")

@st.cache_data
def load_data():
    base_path = os.path.dirname(__file__)
    data_dir = os.path.join(base_path, '..', 'data')
    
    if not os.path.exists(data_dir):
        st.error(f"Папка не знайдена: {data_dir}")
        return pd.DataFrame()
    
    all_frames = []
    
    ua_index_map = {
        23: 1, 24: 2, 5: 3, 6: 4, 27: 5, 25: 6, 26: 7, 7: 8, 11: 9,
        13: 10, 14: 11, 15: 12, 16: 13, 17: 14, 18: 15, 19: 16, 21: 17,
        22: 18, 8: 19, 9: 20, 10: 21, 1: 22, 3: 23, 2: 24, 4: 25
    }

    for filename in os.listdir(data_dir):
        if filename.endswith(".csv"):
            path = os.path.join(data_dir, filename)
            old_id = int(filename.split('_')[2])
        
            df = pd.read_csv(path, index_col=False, header=1, 
                             names=['Year', 'Week', 'SMN', 'SMT', 'VCI', 'TCI', 'VHI'])
             
            df['Year'] = df['Year'].astype(str).str.replace(r'<[^>]*>', '', regex=True)
            
            df = df.dropna()
            df = df[df['Year'].str.contains(r'\d{4}')] 
            
            df['Region'] = ua_index_map.get(old_id, old_id)
            
            all_frames.append(df)
            
    if not all_frames:
        st.error("Немає CSV файлів у папці data")
        return pd.DataFrame()
    
    result_df = pd.concat(all_frames, ignore_index=True)
    
    cols = ['Year', 'Week', 'VHI', 'Region']
    result_df[cols] = result_df[cols].apply(pd.to_numeric)
    
    result_df = result_df[(result_df['VCI'] != -1) & (result_df['TCI'] != -1) & (result_df['VHI'] != -1)]
    
    return result_df

df = load_data()

if 'init' not in st.session_state:
    st.session_state.index = 'VHI'
    st.session_state.region = df['Region'].unique()[0] if not df.empty else ""
    st.session_state.weeks = (1, 52)
    st.session_state.years = (int(df['Year'].min()), int(df['Year'].max()))
    st.session_state.init = True

def reset_filters():
    st.session_state.index = 'VHI'
    st.session_state.region = df['Region'].unique()[0]
    st.session_state.weeks = (1, 52)
    st.session_state.years = (int(df['Year'].min()), int(df['Year'].max()))
    st.session_state.sort_asc = False
    st.session_state.sort_desc = False

col_side, col_main = st.columns([1, 3])

with col_side:
    st.header("Фільтри")
    idx = st.selectbox("Показник", ["VCI", "TCI", "VHI"], key='index')
    reg = st.selectbox("Область", df['Region'].unique(), key='region')
    w_range = st.slider("Тижні", 1, 52, key='weeks')
    y_range = st.slider("Роки", int(df['Year'].min()), int(df['Year'].max()), key='years')
    
    st.subheader("Сортування")
    s_asc = st.checkbox("За зростанням", key='sort_asc')
    s_desc = st.checkbox("За спаданням", key='sort_desc')
    
    if s_asc and s_desc:
        st.warning("Оберіть один тип сортування")
    
    st.button("Скинути фільтри", on_click=reset_filters)

filtered = df[(df['Region'] == reg) & 
              (df['Week'].between(w_range[0], w_range[1])) & 
              (df['Year'].between(y_range[0], y_range[1]))]

if s_asc and not s_desc:
    filtered = filtered.sort_values(by=idx, ascending=True)
elif s_desc and not s_asc:
    filtered = filtered.sort_values(by=idx, ascending=False)

with col_main:
    tab1, tab2, tab3 = st.tabs(["Таблиця", "Динаміка", "Порівняння"])
    
    with tab1:
        st.dataframe(filtered, use_container_width=True)
        
    with tab2:
        chart_df = filtered.sort_values(['Year', 'Week'])
        fig = px.line(chart_df, x='Year', y=idx, color='Year', markers=True,
                      title=f"Зміна {idx} для {reg}")
        st.plotly_chart(fig, use_container_width=True)
        
    with tab3:
        comp_df = df[df['Year'].between(y_range[0], y_range[1]) & 
                     df['Week'].between(w_range[0], w_range[1])]
        avg_df = comp_df.groupby('Region')[idx].mean().reset_index()
        avg_df = avg_df.sort_values(idx)
        
        avg_df['Highlight'] = avg_df['Region'].apply(lambda x: 'Обрана' if x == reg else 'Інші')
        
        fig2 = px.bar(avg_df, x='Region', y=idx, color='Highlight',
                      color_discrete_map={'Обрана': '#EF553B', 'Інші': '#636EFA'},
                      title=f"Середній {idx} по областях за обраний період")
        st.plotly_chart(fig2, use_container_width=True)