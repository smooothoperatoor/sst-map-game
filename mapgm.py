import streamlit as st
import folium
from folium.plugins import MiniMap, Fullscreen
from streamlit_folium import st_folium
import math
import random
import time

# --- Page Setup ---
st.set_page_config(page_title="SST Map Master", page_icon="🗺️", layout="wide")

st.sidebar.title("👨‍💻 Developer Info")
st.sidebar.write("**Name:** Trimbakesh  aka BHAU")
st.sidebar.write("**School:** PM SHRI KV BBK")
st.sidebar.info("Built for paadhai of a very imp sub . Good *uck!")

# --- Distance Calculator ---
def get_distance(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1))*math.cos(math.radians(lat2))*math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

# --- CBSE Board Exam Formatted Locations ---
LOCATIONS = [
    # --- HISTORY ---
    {"name": "Amritsar", "clue": "The place where the Jallianwala Bagh incident took place.", "category": "History", "lat": 31.6340, "lon": 74.8723},
    {"name": "Chauri Chaura", "clue": "The place where the Non-Cooperation Movement was called off.", "category": "History", "lat": 26.6427, "lon": 83.5855},
    {"name": "Dandi", "clue": "The place associated with the breaking of the Salt Law.", "category": "History", "lat": 20.8872, "lon": 72.8420},
    {"name": "Champaran", "clue": "The place where the movement of Indigo Planters took place.", "category": "History", "lat": 26.6470, "lon": 84.9089},
    {"name": "Ahmedabad", "clue": "The place where the Cotton Mill Workers organized Satyagraha.", "category": "History", "lat": 23.0225, "lon": 72.5714},
    {"name": "Kheda", "clue": "The place where the Peasant Satyagraha was organized in Gujarat.", "category": "History", "lat": 22.7506, "lon": 72.6826},
    {"name": "Nagpur", "clue": "The city where the Indian National Congress Session was held in December 1920.", "category": "History", "lat": 21.1458, "lon": 79.0882},
    {"name": "Madras", "clue": "The city where the Indian National Congress Session was held in 1927.", "category": "History", "lat": 13.0827, "lon": 80.2707},
    {"name": "Calcutta", "clue": "The city where the Indian National Congress Session was held in September 1920.", "category": "History", "lat": 22.5726, "lon": 88.3639},

    # --- GEOGRAPHY ---
    {"name": "Salal Dam", "clue": "A major dam located in Jammu and Kashmir.", "category": "Geography", "lat": 33.1517, "lon": 74.8055},
    {"name": "Bhakra Nangal Dam", "clue": "A major dam located on the border of Punjab and Himachal Pradesh.", "category": "Geography", "lat": 31.4093, "lon": 76.3204},
    {"name": "Tehri Dam", "clue": "A major dam located in Uttarakhand.", "category": "Geography", "lat": 30.3789, "lon": 78.4800},
    {"name": "Rana Pratap Sagar Dam", "clue": "A major dam located in Rajasthan.", "category": "Geography", "lat": 24.9283, "lon": 75.5861},
    {"name": "Sardar Sarovar Dam", "clue": "A major dam built on the Narmada River in Gujarat.", "category": "Geography", "lat": 21.8315, "lon": 73.7490},
    {"name": "Hirakud Dam", "clue": "A major dam located in Odisha.", "category": "Geography", "lat": 21.5273, "lon": 83.8741},
    {"name": "Nagarjuna Sagar Dam", "clue": "A major dam located on the border of Telangana and Andhra Pradesh.", "category": "Geography", "lat": 16.5768, "lon": 79.3134},
    {"name": "Tungabhadra Dam", "clue": "A major dam located in Karnataka.", "category": "Geography", "lat": 15.2447, "lon": 76.3314},
    
    {"name": "Mayurbhanj", "clue": "An iron ore mine located in Odisha.", "category": "Geography", "lat": 21.9333, "lon": 86.7333},
    {"name": "Durg", "clue": "An iron ore mine located in Chhattisgarh.", "category": "Geography", "lat": 21.1904, "lon": 81.2849},
    {"name": "Bailadila", "clue": "An iron ore mine located in southern Chhattisgarh.", "category": "Geography", "lat": 18.7303, "lon": 81.2335},
    {"name": "Bellary", "clue": "An iron ore mine located in Karnataka.", "category": "Geography", "lat": 15.1394, "lon": 76.9214},
    {"name": "Kudremukh", "clue": "An iron ore mine located in the Western Ghats of Karnataka.", "category": "Geography", "lat": 13.2505, "lon": 75.2507},
    
    {"name": "Raniganj", "clue": "A major coal mine located in West Bengal.", "category": "Geography", "lat": 23.6153, "lon": 87.1332},
    {"name": "Bokaro", "clue": "A major coal mine located in Jharkhand.", "category": "Geography", "lat": 23.7787, "lon": 85.9786},
    {"name": "Talcher", "clue": "A major coal mine located in Odisha.", "category": "Geography", "lat": 20.9502, "lon": 85.2262},
    {"name": "Neyveli", "clue": "A major lignite coal mine located in Tamil Nadu.", "category": "Geography", "lat": 11.5956, "lon": 79.4883},
    
    {"name": "Digboi", "clue": "The oldest oil field in India, located in Assam.", "category": "Geography", "lat": 27.3879, "lon": 95.6315},
    {"name": "Naharkatia", "clue": "An oil field located in Assam.", "category": "Geography", "lat": 27.2797, "lon": 95.3414},
    {"name": "Mumbai High", "clue": "An offshore oil field located in the Arabian Sea.", "category": "Geography", "lat": 19.3873, "lon": 71.3283},
    {"name": "Bassien", "clue": "An offshore oil field located near Mumbai High.", "category": "Geography", "lat": 19.3516, "lon": 72.0305},
    {"name": "Kalol", "clue": "An oil field located in Gujarat.", "category": "Geography", "lat": 23.2384, "lon": 72.4975},
    {"name": "Ankleshwar", "clue": "A major oil field located in Gujarat.", "category": "Geography", "lat": 21.6264, "lon": 73.0152},
    
    {"name": "Namrup", "clue": "A thermal power plant located in Assam.", "category": "Geography", "lat": 27.1859, "lon": 95.3400},
    {"name": "Singrauli", "clue": "A thermal power plant located in Madhya Pradesh.", "category": "Geography", "lat": 24.1953, "lon": 82.6841},
    {"name": "Ramagundam", "clue": "A thermal power plant located in Telangana.", "category": "Geography", "lat": 18.7618, "lon": 79.4842},
    
    {"name": "Narora", "clue": "A nuclear power plant located in Uttar Pradesh.", "category": "Geography", "lat": 28.1963, "lon": 78.3846},
    {"name": "Kakrapara", "clue": "A nuclear power plant located in Gujarat.", "category": "Geography", "lat": 21.2336, "lon": 73.3486},
    {"name": "Tarapur", "clue": "A nuclear power plant located in Maharashtra.", "category": "Geography", "lat": 19.8291, "lon": 72.6586},
    {"name": "Kalpakkam", "clue": "A nuclear power plant located in Tamil Nadu.", "category": "Geography", "lat": 12.5562, "lon": 80.1751},
    
    {"name": "Mumbai", "clue": "A major cotton textile center in Maharashtra.", "category": "Geography", "lat": 19.0760, "lon": 72.8777},
    {"name": "Indore", "clue": "A major cotton textile center in Madhya Pradesh.", "category": "Geography", "lat": 22.7196, "lon": 75.8577},
    {"name": "Surat", "clue": "A major cotton textile center in Gujarat.", "category": "Geography", "lat": 21.1702, "lon": 72.8311},
    {"name": "Kanpur", "clue": "A major cotton textile center in Uttar Pradesh.", "category": "Geography", "lat": 26.4499, "lon": 80.3319},
    {"name": "Coimbatore", "clue": "A major cotton textile center in Tamil Nadu.", "category": "Geography", "lat": 11.0168, "lon": 76.9558},
    
    {"name": "Durgapur", "clue": "An iron and steel plant located in West Bengal.", "category": "Geography", "lat": 23.5204, "lon": 87.3119},
    {"name": "Bokaro", "clue": "An iron and steel plant located in Jharkhand.", "category": "Geography", "lat": 23.7787, "lon": 85.9786},
    {"name": "Jamshedpur", "clue": "An iron and steel plant located in Jharkhand (Tata Steel).", "category": "Geography", "lat": 22.8046, "lon": 86.2029},
    {"name": "Bhilai", "clue": "An iron and steel plant located in Chhattisgarh.", "category": "Geography", "lat": 21.1938, "lon": 81.3509},
    {"name": "Vijayanagar", "clue": "An iron and steel plant located in Karnataka.", "category": "Geography", "lat": 15.1925, "lon": 76.6669},
    {"name": "Salem", "clue": "An iron and steel plant located in Tamil Nadu.", "category": "Geography", "lat": 11.6643, "lon": 78.1460},
    
    {"name": "Noida", "clue": "A Software Technology Park located in Uttar Pradesh.", "category": "Geography", "lat": 28.5355, "lon": 77.3910},
    {"name": "Gandhinagar", "clue": "A Software Technology Park located in Gujarat.", "category": "Geography", "lat": 23.2156, "lon": 72.6369},
    {"name": "Mumbai", "clue": "A Software Technology Park located in Maharashtra.", "category": "Geography", "lat": 19.0760, "lon": 72.8777},
    {"name": "Pune", "clue": "A Software Technology Park located in Maharashtra.", "category": "Geography", "lat": 18.5204, "lon": 73.8567},
    {"name": "Hyderabad", "clue": "A Software Technology Park located in Telangana.", "category": "Geography", "lat": 17.3850, "lon": 78.4867},
    {"name": "Bengaluru", "clue": "A Software Technology Park located in Karnataka.", "category": "Geography", "lat": 12.9716, "lon": 77.5946},
    {"name": "Chennai", "clue": "A Software Technology Park located in Tamil Nadu.", "category": "Geography", "lat": 13.0827, "lon": 80.2707},
    {"name": "Thiruvananthapuram", "clue": "A Software Technology Park located in Kerala.", "category": "Geography", "lat": 8.5241, "lon": 76.9366},
    
    {"name": "Kandla", "clue": "A major seaport located in Gujarat.", "category": "Geography", "lat": 23.0183, "lon": 70.2227},
    {"name": "Mumbai Port", "clue": "A major seaport located in Maharashtra.", "category": "Geography", "lat": 18.9667, "lon": 72.8333},
    {"name": "Marmagao", "clue": "A major seaport located in Goa.", "category": "Geography", "lat": 15.4052, "lon": 73.8016},
    {"name": "New Mangalore", "clue": "A major seaport located in Karnataka.", "category": "Geography", "lat": 12.9348, "lon": 74.8055},
    {"name": "Kochi", "clue": "A major seaport located in Kerala.", "category": "Geography", "lat": 9.9312, "lon": 76.2673},
    {"name": "Tuticorin", "clue": "A major seaport located in the extreme south of Tamil Nadu.", "category": "Geography", "lat": 8.7642, "lon": 78.1348},
    {"name": "Chennai Port", "clue": "A major artificial seaport located in Tamil Nadu.", "category": "Geography", "lat": 13.0827, "lon": 80.2707},
    {"name": "Visakhapatnam", "clue": "The deepest landlocked seaport located in Andhra Pradesh.", "category": "Geography", "lat": 17.6868, "lon": 83.2185},
    {"name": "Paradip", "clue": "A major seaport located in Odisha.", "category": "Geography", "lat": 20.2642, "lon": 86.6710},
    {"name": "Haldia", "clue": "A major riverine seaport located in West Bengal.", "category": "Geography", "lat": 22.0257, "lon": 88.0583},
    
    {"name": "Amritsar (Raja Sansi)", "clue": "An international airport located in Punjab.", "category": "Geography", "lat": 31.7096, "lon": 74.7973},
    {"name": "Delhi (Indira Gandhi)", "clue": "An international airport located in the National Capital.", "category": "Geography", "lat": 28.5562, "lon": 77.1000},
    {"name": "Mumbai (Chhatrapati Shivaji)", "clue": "An international airport located in Maharashtra.", "category": "Geography", "lat": 19.0896, "lon": 72.8656},
    {"name": "Chennai (Meenam Bakkam)", "clue": "An international airport located in Tamil Nadu.", "category": "Geography", "lat": 12.9941, "lon": 80.1709},
    {"name": "Kolkata (Netaji Subhash Chandra Bose)", "clue": "An international airport located in West Bengal.", "category": "Geography", "lat": 22.6520, "lon": 88.4463},
    {"name": "Hyderabad (Rajiv Gandhi)", "clue": "An international airport located in Telangana.", "category": "Geography", "lat": 17.2403, "lon": 78.4294}
]

# --- Game State Initialization ---
if "game_started" not in st.session_state:
    st.session_state.game_started = False
    st.session_state.q_list = []
    st.session_state.idx = 0
    st.session_state.score = 0
    st.session_state.p1_score = 0
    st.session_state.p2_score = 0
    st.session_state.current_player = 1
    
    st.session_state.guessed = False
    st.session_state.pending_lat = None
    st.session_state.pending_lon = None
    st.session_state.guess_lat = None
    st.session_state.guess_lon = None
    st.session_state.guess_name = None
    
    st.session_state.start_time = 0
    st.session_state.hint_used = False
    st.session_state.last_points = 0
    st.session_state.last_dist = 0
    st.session_state.last_time = 0
    
    st.session_state.question_style_pref = "CBSE Mixed (Locate & Identify)"
    st.session_state.current_style = "Locate"
    st.session_state.mcq_options = []

def setup_round():
    if st.session_state.idx >= len(st.session_state.q_list): return
    loc = st.session_state.q_list[st.session_state.idx]
    pref = st.session_state.question_style_pref
    
    if pref == "Locate & Label Only":
        st.session_state.current_style = "Locate"
    elif pref == "Identify Only":
        st.session_state.current_style = "Identify"
    else:
        st.session_state.current_style = random.choice(["Locate", "Identify"])
        
    if st.session_state.current_style == "Identify":
        # Create multiple choice options (1 correct, 3 random from the same category to be tricky)
        same_cat = [l["name"] for l in LOCATIONS if l["category"] == loc["category"] and l["name"] != loc["name"]]
        if len(same_cat) >= 3:
            choices = random.sample(same_cat, 3)
        else:
            pool = [l["name"] for l in LOCATIONS if l["name"] != loc["name"]]
            choices = random.sample(pool, 3)
            
        choices.append(loc["name"])
        random.shuffle(choices)
        st.session_state.mcq_options = choices

def next_q():
    st.session_state.idx += 1
    st.session_state.guessed = False
    st.session_state.hint_used = False
    st.session_state.pending_lat = None
    st.session_state.pending_lon = None
    st.session_state.guess_lat = None
    st.session_state.guess_lon = None
    st.session_state.guess_name = None
    st.session_state.start_time = time.time()
    
    if st.session_state.game_mode == "Local VS (Pass & Play)":
        st.session_state.current_player = 2 if st.session_state.current_player == 1 else 1
        
    setup_round()

def reset_game():
    st.session_state.game_started = False
    st.session_state.guessed = False
    st.session_state.pending_lat = None
    st.session_state.pending_lon = None

# Logic for Locate & Label
def lock_location():
    st.session_state.guess_lat = st.session_state.pending_lat
    st.session_state.guess_lon = st.session_state.pending_lon
    st.session_state.guessed = True
    
    current_loc = st.session_state.q_list[st.session_state.idx]
    dist = get_distance(st.session_state.guess_lat, st.session_state.guess_lon, current_loc['lat'], current_loc['lon'])
    
    pts = 0
    if dist < 50: pts = 100
    elif dist < 150: pts = 80
    elif dist < 300: pts = 50
    elif dist < 500: pts = 20
    
    time_taken = time.time() - st.session_state.start_time
    if st.session_state.game_mode == "Time Attack (15s limit)" and time_taken > 15:
        pts = 0
        
    if st.session_state.game_mode == "Local VS (Pass & Play)":
        if st.session_state.current_player == 1: st.session_state.p1_score += pts
        else: st.session_state.p2_score += pts
    else:
        st.session_state.score += pts
        
    st.session_state.last_dist = dist
    st.session_state.last_points = pts
    st.session_state.last_time = time_taken

# Logic for Identify
def submit_identify_guess(opt):
    st.session_state.guess_name = opt
    st.session_state.guessed = True
    
    current_loc = st.session_state.q_list[st.session_state.idx]
    time_taken = time.time() - st.session_state.start_time
    
    pts = 0
    if opt == current_loc["name"]:
        pts = 100  # Full points for correct identification
        
    if st.session_state.game_mode == "Time Attack (15s limit)" and time_taken > 15:
        pts = 0
        
    if st.session_state.game_mode == "Local VS (Pass & Play)":
        if st.session_state.current_player == 1: st.session_state.p1_score += pts
        else: st.session_state.p2_score += pts
    else:
        st.session_state.score += pts
        
    st.session_state.last_points = pts
    st.session_state.last_time = time_taken

st.title("🗺️ Class 10 SST Map Master")

# --- Startup Screen / Main Menu ---
if not st.session_state.game_started:
    st.write("### Welcome! Configure your game:")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        syllabus_area = st.selectbox("Select Syllabus Area:", ["All Topics (Mixed)", "History Only", "Geography Only"])
    with col2:
        game_mode = st.selectbox("Select Game Mode:", ["Standard (5 Questions)", "Unlimited Practice", "Time Attack (15s limit)", "Local VS (Pass & Play)"])
    with col3:
        q_style = st.selectbox("Question Type:", ["CBSE Mixed (Locate & Identify)", "Locate & Label Only", "Identify Only"])
        
    if st.button("Start Game", type="primary", use_container_width=True):
        st.session_state.game_mode = game_mode
        st.session_state.question_style_pref = q_style
        
        if syllabus_area == "History Only":
            pool = [loc for loc in LOCATIONS if loc["category"] == "History"]
        elif syllabus_area == "Geography Only":
            pool = [loc for loc in LOCATIONS if loc["category"] == "Geography"]
        else:
            pool = LOCATIONS
            
        if game_mode == "Unlimited Practice":
            st.session_state.q_list = random.sample(pool, len(pool))
        elif game_mode == "Local VS (Pass & Play)":
            st.session_state.q_list = random.sample(pool, min(10, len(pool)))
        else:
            st.session_state.q_list = random.sample(pool, min(5, len(pool)))
            
        st.session_state.idx = 0
        st.session_state.score = 0
        st.session_state.p1_score = 0
        st.session_state.p2_score = 0
        st.session_state.current_player = 1
        st.session_state.start_time = time.time()
        st.session_state.game_started = True
        setup_round()
        st.rerun()

# --- Active Game Logic ---
else:
    if st.session_state.idx < len(st.session_state.q_list):
        current_loc = st.session_state.q_list[st.session_state.idx]
        mode = st.session_state.game_mode
        style = st.session_state.current_style
        
        col1, col2 = st.columns([3, 1])
        with col1:
            if mode == "Local VS (Pass & Play)":
                player_color = "🔵" if st.session_state.current_player == 1 else "🔴"
                st.subheader(f"Round {(st.session_state.idx // 2) + 1} of 5 - {player_color} Player {st.session_state.current_player}'s Turn")
            elif mode == "Unlimited Practice":
                st.subheader(f"Question {st.session_state.idx + 1}")
            else:
                st.subheader(f"Question {st.session_state.idx + 1} of {len(st.session_state.q_list)}")
                
            if style == "Locate":
                st.markdown(f"### 📍 Locate & Label: **{current_loc['clue']}**")
                if st.session_state.hint_used:
                    st.info(f"💡 **Hint:** You are looking for **{current_loc['name']}**.")
                elif not st.session_state.guessed:
                    if st.button("💡 Need a Hint?"):
                        st.session_state.hint_used = True
                        st.rerun()
            else:
                st.markdown(f"### 📍 Identify the feature marked on the map:")
                st.markdown(f"**Clue:** {current_loc['clue']}")
            
        with col2:
            if mode == "Local VS (Pass & Play)":
                st.markdown(f"**P1 Score:** {st.session_state.p1_score}")
                st.markdown(f"**P2 Score:** {st.session_state.p2_score}")
            else:
                st.markdown(f"### Score: {st.session_state.score}")
        
        # --- UI for LOCATE mode ---
        if style == "Locate":
            if st.session_state.pending_lat and not st.session_state.guessed:
                st.warning("📍 Point selected! Click below to confirm.")
                st.button("🔒 Lock Location", on_click=lock_location, type="primary", use_container_width=True)
            elif not st.session_state.guessed:
                st.info("Click anywhere on the map to place your pointer.")

        # --- MAP GENERATION ---
        m = folium.Map(location=[22.0, 79.0], zoom_start=4.5, min_zoom=4)
        Fullscreen(position='topleft').add_to(m)
        MiniMap(toggle_display=True, position='bottomright').add_to(m)
        
        # State Boundaries Overlay
        folium.GeoJson(
            "https://gist.githubusercontent.com/jbrobst/56c13bbbf9d97d187fea01ca62ea5112/raw/e388c4cae20aa53cb5090210a42ebb9b765c0a36/india_states.geojson",
            name="State Boundaries",
            style_function=lambda x: {'fillColor': '#ffffff', 'color': '#000000', 'fillOpacity': 0.05, 'weight': 1.5}
        ).add_to(m)
        
        folium.TileLayer(
            'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
            attr='Esri',
            name='Satellite View'
        ).add_to(m)
        folium.LayerControl().add_to(m)
        
        # Draw Map Elements Based on Style
        if style == "Locate":
            if st.session_state.pending_lat and not st.session_state.guessed:
                folium.Marker(
                    (st.session_state.pending_lat, st.session_state.pending_lon), 
                    tooltip="Pending Guess", 
                    icon=folium.Icon(color="blue", icon="pushpin")
                ).add_to(m)
            
            if st.session_state.guessed:
                actual_coords = (current_loc['lat'], current_loc['lon'])
                guess_coords = (st.session_state.guess_lat, st.session_state.guess_lon)
                folium.Marker(actual_coords, tooltip="Correct Location", icon=folium.Icon(color="green", icon="check")).add_to(m)
                folium.Marker(guess_coords, tooltip="Your Locked Guess", icon=folium.Icon(color="red", icon="remove")).add_to(m)
                folium.PolyLine([actual_coords, guess_coords], color="blue", weight=2, dash_array="5").add_to(m)
                
            map_data = st_folium(m, width=1200, height=500, key=f"map_{st.session_state.idx}_{st.session_state.guessed}", returned_objects=["last_clicked"])
            
            if map_data and map_data.get("last_clicked") and not st.session_state.guessed:
                new_lat = map_data["last_clicked"]["lat"]
                new_lon = map_data["last_clicked"]["lng"]
                if st.session_state.pending_lat != new_lat or st.session_state.pending_lon != new_lon:
                    st.session_state.pending_lat = new_lat
                    st.session_state.pending_lon = new_lon
                    st.rerun()
                    
        elif style == "Identify":
            # For Identify, show the correct location permanently as a red question mark
            folium.Marker(
                (current_loc['lat'], current_loc['lon']), 
                tooltip="Identify this feature!", 
                icon=folium.Icon(color="red", icon="question-sign")
            ).add_to(m)
            
            # Disable click returns to prevent lag in MCQ mode
            st_folium(m, width=1200, height=500, key=f"map_{st.session_state.idx}", returned_objects=[])

        # --- RESULTS & MCQ BUTTONS ---
        if not st.session_state.guessed and style == "Identify":
            st.write("### What is the name of this location?")
            cols = st.columns(4)
            for i, opt in enumerate(st.session_state.mcq_options):
                cols[i].button(opt, on_click=submit_identify_guess, args=(opt,), use_container_width=True)

        if st.session_state.guessed:
            pts = st.session_state.last_points
            time_taken = st.session_state.last_time
            
            if mode == "Time Attack (15s limit)" and time_taken > 15:
                st.error(f"⏰ Time's up! You took {time_taken:.1f} seconds. (0 points)")
            else:
                if style == "Locate":
                    dist = st.session_state.last_dist
                    st.info(f"You were **{int(dist)} km** away! Earned **{pts} points**.")
                    st.success(f"✅ The exact location was **{current_loc['name']}**.")
                elif style == "Identify":
                    if st.session_state.guess_name == current_loc["name"]:
                        st.success(f"✅ Correct! It is **{current_loc['name']}**. Earned {pts} points in {time_taken:.1f}s.")
                    else:
                        st.error(f"❌ Incorrect. You chose {st.session_state.guess_name}, but the correct answer was **{current_loc['name']}**. (0 points)")
                        
            st.button("Next Question", on_click=next_q, type="primary")

    else:
        st.balloons()
        if st.session_state.game_mode == "Local VS (Pass & Play)":
            st.success("🎉 Game Over!")
            st.write(f"### Player 1: {st.session_state.p1_score} | Player 2: {st.session_state.p2_score}")
            if st.session_state.p1_score > st.session_state.p2_score:
                st.write("## 🔵 Player 1 Wins!")
            elif st.session_state.p2_score > st.session_state.p1_score:
                st.write("## 🔴 Player 2 Wins!")
            else:
                st.write("## 🤝 It's a Tie!")
        else:
            max_score = len(st.session_state.q_list) * 100
            st.success(f"🎉 Game Over! Final Score: {st.session_state.score} / {max_score}")
            
        st.button("Return to Main Menu", on_click=reset_game)
