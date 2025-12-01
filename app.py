import streamlit as st

st.set_page_config(page_title="portal web tugas", page_icon="🚀", layout="wide")

st.title("Nama: Pangeran Maharesi Dunia")
st.title("Kelas: 4IA08")
st.title("NPM: 51422279")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("🧮 Logical Calculator Dengan Deep Learning")
    st.link_button("Go to App", "https://logical-calc-with-deep-learning-e4wfcljrxkqgpdg4h6ggju.streamlit.app")

    st.subheader("📈 Prediksi Saham")
    st.link_button("Go to App", "https://prediksi-saham-2ayyskgra35vc57suwappcc.streamlit.app/")

with col2:
    st.subheader("🧠 RNN Prediksi Teks")
    st.link_button("Go to App", "https://rnn-prediksi-text-azgjz32afbff6dbng4ctbd.streamlit.app/")

    st.subheader("🔍 Mengenal Objek (YOLO)")
    st.link_button("Go to App", "https://mengenal-objek-dengan-yolo-mvccotabjjwknbjz3dqshj.streamlit.app/")