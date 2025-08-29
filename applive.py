import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set Seaborn theme
sns.set_theme(style="whitegrid")
sns.set_palette("pastel")

# Page Configuration
st.set_page_config(page_title="The Social Scroll & Cosmetics Dashboard", layout="wide")
st.markdown("<h1 style='text-align: center; color: #DB4C77;'>💄 The Social Scroll - Cosmetic Product Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: gray;'>Upload your survey (.xlsx) or product dataset (.csv) to explore buying behavior and trends</h4>", unsafe_allow_html=True)
st.markdown("---")

# Upload section
uploaded_file = st.file_uploader("📂 Upload a `.csv` (cosmetic data) or `.xlsx` (survey data)", type=["csv", "xlsx"])

# Helper: Fuzzy column matcher
def get_col(df, keyword):
    for col in df.columns:
        if keyword.lower() in col.lower():
            return col
    return None

if uploaded_file:
    filename = uploaded_file.name.lower()

    # 🧴 If CSV → Cosmetic Dataset
    if filename.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
        st.header("💄 Cosmetic Product Data Analysis")

        st.subheader("🔍 Data Preview")
        st.dataframe(df.head(), use_container_width=True)

        st.subheader("🧾 Dataset Info")
        st.write("**Columns:**", df.columns.tolist())
        st.write("**Shape:**", df.shape)
        with st.expander("🧼 Missing Values"):
            st.write(df.isnull().sum())
        with st.expander("📈 Descriptive Statistics"):
            st.write(df.describe())

        if 'Price' in df.columns:
            st.subheader("💰 Price Distribution")
            fig, ax = plt.subplots()
            sns.histplot(df['Price'], kde=True, color='skyblue', ax=ax)
            ax.set_title("Price Distribution")
            st.pyplot(fig)

        if 'Rank' in df.columns:
            st.subheader("🏆 Product Rank Distribution")
            fig, ax = plt.subplots()
            sns.histplot(df['Rank'], kde=True, color='salmon', ax=ax)
            ax.set_title("Product Rank Distribution")
            st.pyplot(fig)

        if 'Brand' in df.columns:
            st.subheader("🏢 Top 10 Brands by Product Count")
            top_brands = df['Brand'].value_counts().head(10)
            fig, ax = plt.subplots()
            sns.barplot(x=top_brands.values, y=top_brands.index, palette='viridis', ax=ax)
            ax.set_title("Top Brands")
            st.pyplot(fig)

        skin_columns = ['Combination', 'Dry', 'Normal', 'Oily', 'Sensitive']
        skin_present = [col for col in skin_columns if col in df.columns]
        if len(skin_present) >= 2:
            st.subheader("🧬 Skin Type Suitability Correlation")
            fig, ax = plt.subplots()
            sns.heatmap(df[skin_present].corr(), annot=True, cmap="YlGnBu", linewidths=0.5, ax=ax)
            st.pyplot(fig)

        st.success("✅ Cosmetic product analysis complete!")

    # 📊 If XLSX → Survey Dataset
    elif filename.endswith('.xlsx'):
        df = pd.read_excel(uploaded_file, sheet_name='Form responses 1')
        st.header("📱 Survey Insights – The Social Scroll")

        st.subheader("🔍 Survey Data Preview")
        st.dataframe(df.head(), use_container_width=True)

        # Age & Year of Study
        col1, col2 = st.columns(2)
        age_col = get_col(df, 'age')
        year_col = get_col(df, 'year of study')
        with col1:
            if age_col:
                st.write("🎂 Age Distribution")
                fig, ax = plt.subplots()
                sns.histplot(df[age_col], kde=True, ax=ax)
                ax.set_title("Age Distribution")
                st.pyplot(fig)
        with col2:
            if year_col:
                st.write("📘 Year of Study")
                st.bar_chart(df[year_col].value_counts())

        # Spending
        spend_col = get_col(df, 'spend')
        if spend_col:
            st.subheader("💸 Monthly Cosmetic Spending")
            st.bar_chart(df[spend_col].value_counts())

        # Social Media Platforms
        platform_col = get_col(df, 'platform')
        if platform_col:
            st.subheader("📱 Influential Platforms")
            exploded = df[platform_col].dropna().str.split(', ').explode().value_counts()
            fig, ax = plt.subplots()
            sns.barplot(x=exploded.values, y=exploded.index, ax=ax)
            ax.set_title("Most Influential Social Media Platforms")
            st.pyplot(fig)

        # Influencer Behavior
        st.subheader("🌟 Influence Behavior")
        col3, col4 = st.columns(2)
        check_col = get_col(df, 'check influencer')
        buy_col = get_col(df, 'bought a cosmetic')
        disc_col = get_col(df, 'discount')
        with col3:
            if check_col:
                st.write("📺 Check Influencer Videos Before Buying?")
                st.bar_chart(df[check_col].value_counts())
            if buy_col:
                st.write("🛍️ Bought Products Due to Influencers?")
                st.bar_chart(df[buy_col].value_counts())
        with col4:
            if disc_col:
                st.write("🏷️ Discounts/Promotions Influence")
                st.bar_chart(df[disc_col].value_counts())

        # Factors influencing purchase
        factor_col = get_col(df, 'factors do you consider')
        if factor_col:
            st.subheader("💡 Key Purchase Considerations")
            exploded = df[factor_col].dropna().str.split(', ').explode().value_counts()
            fig, ax = plt.subplots()
            sns.barplot(x=exploded.values, y=exploded.index, palette="pastel", ax=ax)
            ax.set_title("Top Factors")
            st.pyplot(fig)

        # Influence score
        score_col = get_col(df, 'likely to try')
        if score_col:
            st.subheader("🔮 Influence Score (1–5 Scale)")
            df['Influence Score'] = pd.to_numeric(df[score_col], errors='coerce')
            fig, ax = plt.subplots()
            sns.histplot(df['Influence Score'].dropna(), bins=5, color="#6A5ACD", ax=ax)
            ax.set_title("Willingness to Try New Brand")
            st.pyplot(fig)

        st.success("✅ Survey analysis complete!")

else:
    st.info("📁 Please upload a `.csv` (product) or `.xlsx` (survey) file to begin.")
