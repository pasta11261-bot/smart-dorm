import streamlit as st

# Sayfa Ayarları
st.set_page_config(page_title="Smart Dorm Matcher", page_icon="🏠", layout="centered")

# Başlık ve Açıklama
st.title("🏠 Smart Dormitory: Compatibility Matcher")
st.markdown("""
Bu uygulama, anket verilerini matematiksel bir modele dönüştüren **'Compatibility Index'** algoritmasını kullanır.
İki öğrenci arasındaki yaşam tarzı uyumunu saniyeler içinde hesaplar.
""")

# Raporunuzdaki 'Importance Rating' değerlerine göre ağırlıklar
# Sleep Schedule (~95%), Cleanliness (~82%), Ventilation (~75%)
W_SLEEP = 0.95
W_CLEAN = 0.82
W_VENT = 0.75
TOTAL_W = W_SLEEP + W_CLEAN + W_VENT

st.divider()

# İki sütunlu arayüz (Öğrenci 1 ve Öğrenci 2 için)
col1, col2 = st.columns(2)

with col1:
    st.header("👤 Student 1")
    s1_sleep = st.slider("Sleep Schedule (0: Night Owl - 10: Early Bird)", 0, 10, 5, key="s1_s")
    s1_clean = st.slider("Cleanliness (0: Low - 10: High)", 0, 10, 5, key="s1_c")
    s1_vent = st.slider("Ventilation (0: Closed - 10: Open)", 0, 10, 5, key="s1_v")

with col2:
    st.header("👤 Student 2")
    s2_sleep = st.slider("Sleep Schedule (0: Night Owl - 10: Early Bird)", 0, 10, 5, key="s2_s")
    s2_clean = st.slider("Cleanliness (0: Low - 10: High)", 0, 10, 5, key="s2_c")
    s2_vent = st.slider("Ventilation (0: Closed - 10: Open)", 0, 10, 5, key="s2_v")

# Hesaplama Butonu
if st.button("Calculate Compatibility %"):
    # Farkları hesapla (0-1 arasına normalize et)
    diff_sleep = abs(s1_sleep - s2_sleep) / 10
    diff_clean = abs(s1_clean - s2_clean) / 10
    diff_vent = abs(s1_vent - s2_vent) / 10
    
    # Ağırlıklı ortalama farkı bul
    weighted_diff = (diff_sleep * W_SLEEP + diff_clean * W_CLEAN + diff_vent * W_VENT) / TOTAL_W
    
    # Uyum yüzdesini hesapla
    match_percentage = (1 - weighted_diff) * 100
    
    # Sonuç Ekranı
    st.divider()
    st.markdown(f"<h2 style='text-align: center;'>Match Score: %{match_percentage:.1f}</h2>", unsafe_allow_html=True)
    
    # Görsel Geri Bildirim
    if match_percentage >= 85:
        st.success("🎉 **IDEAL MATCH!** These students are highly compatible.")
        st.balloons()
    elif match_percentage >= 65:
        st.warning("🤝 **GOOD MATCH.** They can live together with minor adjustments.")
    else:
        st.error("⚠️ **LOW COMPATIBILITY.** High risk of conflict. Roommate change recommended.")
    
    # Şov için ilerleme çubuğu
    st.progress(match_percentage / 100)
    
    st.info(f"Formula Used: Index = Σ(w_i * x_i) based on our project's Weighting Logic.")