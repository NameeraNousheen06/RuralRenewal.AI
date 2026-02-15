import requests
import pandas as pd
import streamlit as st

# Function to count facilities
def count_facilities_osm(lat, lon, radius=100000):
    overpass_url = "http://overpass-api.de/api/interpreter"
    
    queries = {
        "schools": f'node["amenity"="school"](around:{radius},{lat},{lon});',
        "hospitals": f'node["amenity"="hospital"](around:{radius},{lat},{lon});',
        "post_offices": f'node["amenity"="post_office"](around:{radius},{lat},{lon});',
        "police_stations": f'node["amenity"="police"](around:{radius},{lat},{lon});',
        "fire_stations": f'node["amenity"="fire_station"](around:{radius},{lat},{lon});',
        "pharmacies": f'node["amenity"="pharmacy"](around:{radius},{lat},{lon});'
    }
    
    # Initialize variables to store counts
    counts = {key: 0 for key in queries}
    
    # Loop through queries and count results
    for key, query in queries.items():
        full_query = f"[out:json];{query}out;"
        response = requests.get(overpass_url, params={'data': full_query})
        data = response.json()
        
        # Count the number of elements for the current facility type
        counts[key] = len(data.get('elements', []))

    return counts

# Function to calculate ratios
def calculate_ratios(population, counts):
    ratios = {}
    for key, count in counts.items():
        ratios[key] = count / population if population > 0 else 0
    return ratios

# Function to check if any ratio is below the threshold and generate warnings
def check_warnings(ratios, thresholds):
    warnings = {}
    for key, ratio in ratios.items():
        if ratio < thresholds[key]:
            warnings[key] = f"Warning: {key.replace('_', ' ').title()} ratio is too low. More {key.replace('_', ' ')} needed."
        else:
            warnings[key] = "No Warning"
    return warnings

# Main Streamlit app
def main():
    st.title("Facility Ratio Calculator")
    st.sidebar.header("Upload Data")

    # File uploader for CSV file
    uploaded_file = st.sidebar.file_uploader("Upload CSV file", type="csv")
    
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        df.columns = df.columns.str.strip()

        st.write("### Data Preview")
        st.dataframe(df.head())

        # Instructions
        st.write("""
        This app calculates the facility-to-population ratios and provides warnings
        for insufficient infrastructure (schools, hospitals, post offices, etc.).
        """)
        
        # Display description of ratios
        st.write("""
        **Description of Ratios:**
        1. **School Ratio:** Indicates the availability of schools in relation to the population. (Reference: 1 school per 100 people)
        2. **Hospital Ratio:** Indicates the availability of hospitals in relation to the population. (Reference: 1 hospital per 200 people)
        3. **Post Office Ratio:** Indicates the availability of post offices in relation to the population. (Reference: 1 post office per 200 people)
        4. **Police Station Ratio:** Indicates the availability of police stations in relation to the population. (Reference: 1 police station per 500 people)
        5. **Fire Station Ratio:** Indicates the availability of fire stations in relation to the population. (Reference: 1 fire station per 1000 people)
        6. **Pharmacy Ratio:** Indicates the availability of pharmacies in relation to the population. (Reference: 1 pharmacy per 150 people)
        """)

        # Threshold values for ratios
        thresholds = {
            "schools": 0.01,    # Example: 1 school per 100 people
            "hospitals": 0.005,  # Example: 1 hospital per 200 people
            "post_offices": 0.005,  # Example: 1 post office per 200 people
            "police_stations": 0.002,  # Example: 1 police station per 500 people
            "fire_stations": 0.001,  # Example: 1 fire station per 1000 people
            "pharmacies": 0.00667  # Example: 1 pharmacy per 150 people
        }

        # Iterate through rows and calculate ratios for each taluka
        for index, row in df.iterrows():
            population = row['Population']
            latitude = row['Latitude']
            longitude = row['Longitude']
            name = row['Name']

            # Get the facility counts
            counts = count_facilities_osm(latitude, longitude)
            
            # Calculate the ratios
            ratios = calculate_ratios(population, counts)
            
            # Check warnings
            warnings = check_warnings(ratios, thresholds)

            # Display Taluka and Population info
            st.write(f"**Taluka**: {name} | **Population**: {population}")

            # Prepare data for the table
            table_data = []
            for key in counts.keys():
                table_data.append({
                    "Ratio Name": key.replace("_", " ").title(),
                    "Ratio": f"{ratios[key]:.5f}",
                    "Warning": warnings[key]
                })

            # Display the table
            table_df = pd.DataFrame(table_data)
            st.table(table_df)
            
            st.write("-" * 50)

if __name__ == "__main__":
    main()
