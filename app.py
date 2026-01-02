import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page setup
st.set_page_config(page_title="India Water Potential Calculator", page_icon="💧", layout="wide")
st.title("💧 India Water Potential Calculator")
st.write("Using actual rainfall data to calculate your water harvesting potential")

# Load your India rainfall dataset
@st.cache_data
def load_rainfall_data():
    try:
        # Load your actual CSV file - replace with your dataset path
        df = pd.read_csv('india_rainfall_data.csv')
        st.success("✅ Your India rainfall dataset loaded successfully!")
        return df
    except FileNotFoundError:
        st.error("❌ Dataset file not found. Using sample data.")
        # Fallback sample data
        return create_sample_data()
    except Exception as e:
        st.error(f"❌ Error loading dataset: {e}")
        return create_sample_data()

def create_sample_data():
    """Sample data structure - replace with your actual data"""
    data = {
        'State': ['Maharashtra', 'Maharashtra', 'Maharashtra', 'Delhi', 'Tamil Nadu', 
                 'Karnataka', 'West Bengal', 'Gujarat', 'Rajasthan', 'Kerala',
                 'Uttar Pradesh', 'Andhra Pradesh', 'Telangana', 'Punjab', 'Haryana'],
        'District': ['Mumbai', 'Pune', 'Nagpur', 'New Delhi', 'Chennai', 
                    'Bengaluru Urban', 'Kolkata', 'Ahmedabad', 'Jaipur', 'Thiruvananthapuram',
                    'Lucknow', 'Hyderabad', 'Hyderabad', 'Amritsar', 'Gurgaon'],
        'City': ['Mumbai', 'Pune', 'Nagpur', 'Delhi', 'Chennai', 
                'Bengaluru', 'Kolkata', 'Ahmedabad', 'Jaipur', 'Thiruvananthapuram',
                'Lucknow', 'Hyderabad', 'Hyderabad', 'Amritsar', 'Gurgaon'],
        'Annual_Rainfall_mm': [2400, 722, 1200, 800, 1400, 970, 1800, 800, 550, 3200, 
                              900, 790, 790, 700, 600],
        'Jan': [3, 5, 15, 23, 25, 5, 10, 2, 7, 23, 20, 5, 5, 30, 25],
        'Feb': [1, 3, 10, 21, 10, 7, 20, 1, 10, 25, 15, 8, 8, 35, 20],
        'Mar': [1, 5, 8, 17, 12, 15, 30, 1, 7, 40, 10, 10, 10, 40, 15],
        'Apr': [1, 10, 12, 9, 18, 45, 50, 1, 7, 120, 10, 20, 20, 30, 10],
        'May': [14, 20, 20, 9, 47, 105, 130, 5, 20, 220, 20, 35, 35, 35, 15],
        'Jun': [523, 120, 150, 74, 55, 80, 280, 100, 60, 320, 100, 110, 110, 70, 80],
        'Jul': [840, 200, 250, 187, 98, 110, 330, 300, 200, 230, 280, 180, 180, 200, 150],
        'Aug': [585, 180, 220, 176, 128, 140, 330, 250, 180, 160, 270, 180, 180, 180, 120],
        'Sep': [306, 150, 180, 121, 150, 175, 280, 150, 80, 150, 180, 180, 180, 100, 80],
        'Oct': [63, 80, 60, 15, 303, 170, 150, 30, 20, 240, 30, 100, 100, 20, 10],
        'Nov': [16, 30, 20, 4, 350, 60, 30, 10, 3, 160, 3, 30, 30, 10, 5],
        'Dec': [4, 10, 10, 9, 140, 15, 10, 2, 3, 70, 10, 5, 5, 15, 10]
    }
    return pd.DataFrame(data)

# Load the dataset
rainfall_df = load_rainfall_data()

# Display dataset info
st.sidebar.header("📊 Dataset Info")
st.sidebar.write(f"Total Locations: {len(rainfall_df)}")
st.sidebar.write(f"States Covered: {rainfall_df['State'].nunique()}")
st.sidebar.write(f"Districts Covered: {rainfall_df['District'].nunique()}")

# User inputs in columns
col1, col2 = st.columns([2, 1])

with col1:
    st.header("📍 Select Your Location")
    
    # State selection
    state = st.selectbox("Select State", sorted(rainfall_df['State'].unique()))
    
    # District selection based on state
    state_districts = rainfall_df[rainfall_df['State'] == state]['District'].unique()
    district = st.selectbox("Select District", sorted(state_districts))
    
    # Get location data
    location_data = rainfall_df[(rainfall_df['State'] == state) & 
                              (rainfall_df['District'] == district)].iloc[0]
    
    rainfall = location_data['Annual_Rainfall_mm']
    city = location_data['City']
    
    # Display location info
    st.success(f"**📍 {city}, {district}, {state}**")
    st.metric("Annual Rainfall", f"{rainfall} mm")
    
    # Show monthly rainfall breakdown
    with st.expander("📅 View Monthly Rainfall Breakdown"):
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        monthly_rain = [location_data[month] for month in months]
        
        fig_monthly, ax_monthly = plt.subplots(figsize=(10, 4))
        bars = ax_monthly.bar(months, monthly_rain, color='lightblue', edgecolor='darkblue')
        ax_monthly.set_title(f'Monthly Rainfall in {city}', fontweight='bold')
        ax_monthly.set_ylabel('Rainfall (mm)')
        ax_monthly.grid(axis='y', alpha=0.3)
        
        # Add values on bars
        for bar, value in zip(bars, monthly_rain):
            if value > 0:  # Only show values for non-zero rainfall
                ax_monthly.text(bar.get_x() + bar.get_width()/2., value + 5,
                              f'{value}', ha='center', va='bottom', fontsize=8)
        
        plt.xticks(rotation=45)
        st.pyplot(fig_monthly)

with col2:
    st.header("🏠 System Details")
    
    roof_area = st.number_input("Roof Area (sq. meters)", 
                               min_value=10, max_value=10000, value=100, step=10)
    
    family_members = st.number_input("Family Members", 
                                    min_value=1, max_value=50, value=4)
    
    daily_usage = st.slider("Water Usage per Person (liters/day)", 
                           min_value=50, max_value=200, value=135)
    
    runoff_coeff = st.slider("Collection Efficiency", 
                            min_value=0.5, max_value=0.95, value=0.8, step=0.05)

# Calculate water potential
if st.button("🚀 Calculate Water Potential", type="primary", use_container_width=True):
    
    # Calculations
    rainfall_m = rainfall / 1000
    total_harvestable = roof_area * rainfall_m * runoff_coeff * 1000
    
    daily_family_need = family_members * daily_usage
    annual_family_need = daily_family_need * 365
    days_supported = total_harvestable / daily_family_need
    percentage_met = (total_harvestable / annual_family_need) * 100
    
    # Results display
    st.header("💧 Water Potential Results")
    
    # Key metrics
    col3, col4, col5, col6 = st.columns(4)
    
    with col3:
        st.metric("Total Water Harvested", f"{total_harvestable:,.0f} L")
    with col4:
        st.metric("Daily Family Need", f"{daily_family_need:,.0f} L/day")
    with col5:
        st.metric("Days Supported", f"{days_supported:.0f} days")
    with col6:
        st.metric("Annual Need Met", f"{percentage_met:.1f}%")
    
    # Detailed analysis in tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Water Balance", "💧 Storage Planning", "💰 Cost Analysis", "🚀 Recommendations"])
    
    with tab1:
        st.subheader("Water Balance Analysis")
        
        fig_balance, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
        
        # Plot 1: Harvest vs Need
        categories1 = ['Annual Harvest', 'Annual Need']
        values1 = [total_harvestable, annual_family_need]
        colors1 = ['#2ecc71', '#e74c3c']
        
        bars1 = ax1.bar(categories1, values1, color=colors1, alpha=0.8)
        ax1.set_title('Water Harvest vs Family Need')
        ax1.set_ylabel('Liters per Year')
        
        for bar, value in zip(bars1, values1):
            ax1.text(bar.get_x() + bar.get_width()/2., value + 1000,
                    f'{value:,.0f}L', ha='center', va='bottom', fontweight='bold')
        
        # Plot 2: Days supported
        time_periods = ['1 Week', '1 Month', '3 Months', '6 Months', '1 Year', 'Your Supply']
        days_periods = [7, 30, 90, 180, 365, min(days_supported, 400)]
        colors2 = ['#ff6b6b', '#ffa726', '#ffee58', '#9ccc65', '#66bb6a', '#3498db']
        
        bars2 = ax2.bar(time_periods, days_periods, color=colors2, alpha=0.8)
        ax2.set_title('Water Supply Duration')
        ax2.set_ylabel('Days')
        plt.xticks(rotation=45)
        
        for bar, value in zip(bars2, days_periods):
            ax2.text(bar.get_x() + bar.get_width()/2., value + 5,
                    f'{value} days', ha='center', va='bottom', fontsize=8)
        
        plt.tight_layout()
        st.pyplot(fig_balance)
        
        # Water security assessment
        st.subheader("🔒 Water Security Assessment")
        if days_supported >= 365:
            st.success("**Excellent Water Security** - Your system can provide year-round water independence!")
        elif days_supported >= 180:
            st.warning("**Good Water Security** - Your system covers most of the year")
        elif days_supported >= 90:
            st.info("**Moderate Water Security** - Your system provides seasonal coverage")
        else:
            st.error("**Limited Water Security** - Consider expanding your system")
    
    with tab2:
        st.subheader("Storage Tank Planning")
        
        # Tank size recommendations
        tank_sizes = {
            "Small (1,000L)": 1000,
            "Medium (5,000L)": 5000,
            "Large (10,000L)": 10000,
            "X-Large (20,000L)": 20000,
            "Commercial (50,000L)": 50000
        }
        
        st.write("**Tank Requirements:**")
        for tank_name, tank_size in tank_sizes.items():
            num_tanks = total_harvestable / tank_size
            if num_tanks >= 0.1:  # Only show relevant sizes
                st.write(f"- {num_tanks:.1f} × {tank_name} tank")
        
        # Optimal tank size (3 months supply)
        optimal_tank = daily_family_need * 90
        st.metric("Recommended Tank Size", f"{optimal_tank:,.0f} liters", "3 months supply")
    
    with tab3:
        st.subheader("Cost-Benefit Analysis")
        
        # Cost calculations
        water_saved_kl = total_harvestable / 1000
        cost_savings = water_saved_kl * 20  # ₹20 per KL
        system_cost = optimal_tank * 5  # ₹5 per liter for system
        
        col7, col8, col9 = st.columns(3)
        with col7:
            st.metric("Annual Water Savings", f"₹{cost_savings:,.0f}")
        with col8:
            st.metric("System Cost Estimate", f"₹{system_cost:,.0f}")
        with col9:
            payback_years = system_cost / cost_savings if cost_savings > 0 else 0
            st.metric("Payback Period", f"{payback_years:.1f} years")
    
    with tab4:
        st.subheader("System Recommendations")
        
        if total_harvestable < 20000:
            st.info("""
            **Small Scale System (₹10,000 - ₹50,000)**
            - 1,000-2,000 liter storage tank
            - Basic sand and gravel filtration
            - Ideal for gardening and non-potable uses
            - Simple recharge pit
            """)
        elif total_harvestable < 50000:
            st.warning("""
            **Medium Scale System (₹50,000 - ₹1,50,000)**
            - 5,000-10,000 liter storage capacity
            - Multi-stage filtration system
            - Can meet 30-60% of household needs
            - Recharge trench with borewell
            """)
        else:
            st.success("""
            **Large Scale System (₹1,50,000 - ₹5,00,000)**
            - 15,000+ liter storage capacity
            - Advanced UV/RO filtration for drinking water
            - Can meet 70-100% of household needs
            - Comprehensive recharge system
            - Eligible for government subsidies
            """)

# Footer
st.markdown("---")
st.write("💧 **Using actual India rainfall data for accurate water potential calculations**")

# Dataset upload option
st.sidebar.header("📤 Update Dataset")
uploaded_file = st.sidebar.file_uploader("Upload your rainfall data CSV", type=['csv'])
if uploaded_file is not None:
    try:
        new_df = pd.read_csv(uploaded_file)
        rainfall_df = new_df
        st.sidebar.success("✅ Dataset updated successfully!")
    except Exception as e:
        st.sidebar.error(f"Error: {e}")