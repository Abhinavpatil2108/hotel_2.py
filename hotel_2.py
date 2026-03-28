import streamlit as st
import time
import pandas as pd

# 1. Page Configuration (सबसे पहले होना चाहिए)
st.set_page_config(page_title="PATILWADA", layout="wide", page_icon="🏨")

# --- SHARED DATABASE (Session State) ---
if 'all_orders' not in st.session_state:
    st.session_state['all_orders'] = []

# --- 2. PREMIUM WELCOME ANIMATION ---
if 'animated' not in st.session_state:
    placeholder = st.empty()
    with placeholder.container():
        st.markdown("""
            <style>
            .stApp {
                background: linear-gradient(rgba(0,0,0,0.7), rgba(0,0,0,0.8)), 
                            url('https://images.unsplash.com/photo-1514362545857-3bc16c4c7d1b?q=80&w=2070') no-repeat center center fixed;
                background-size: cover;
            }
            .welcome-box {
                text-align: center;
                margin-top: 12%;
                padding: 60px;
                border: 3px solid #D4AF37;
                border-radius: 25px;
                background: rgba(0,0,0,0.4);
                box-shadow: 0 0 40px rgba(212, 175, 55, 0.4);
                animation: fadeIn 2.5s ease-in-out;
            }
            .hotel-name {
                font-size: 90px;
                font-weight: 900;
                color: #D4AF37;
                letter-spacing: 12px;
                text-shadow: 0 0 20px rgba(212,175,55,0.8);
                font-family: 'serif';
            }
            @keyframes fadeIn {
                0% { opacity: 0; transform: scale(0.8); }
                100% { opacity: 1; transform: scale(1); }
            }
            </style>
            <div class="welcome-box">
                <div class="hotel-name">PATILWADA</div>
                <p style='color: white; font-size: 22px; letter-spacing: 4px;'>ROYAL TASTE • ROYAL EXPERIENCE</p>
            </div>
        """, unsafe_allow_html=True)
        st.snow()
        time.sleep(4)
    placeholder.empty()
    st.session_state['animated'] = True

# --- 3. MENU DATA (Veg & Non-Veg 50+ Items) ---
common_extras = {
    "🥤 Sides & Beverages": {"Mineral Water": 20, "Masala Chass": 30, "Roasted Papad": 15, "Masala Papad": 45, "Cold Drink": 40}
}

veg_data = {
    "🟢 Starters": {"Paneer Tikka": 220, "Veg Crispy": 190, "Hara Bhara Kabab": 180, "Mushroom Tikka": 210, "Paneer 65": 230},
    "🟢 Main Course": {"Paneer Butter Masala": 300, "Veg Maratha": 280, "Dal Tadka": 180, "Kaju Curry": 320, "Shev Bhaji": 170},
    "🥖 Roti & Bhakri": {"Bajri Bhakri": 40, "Jowar Bhakri": 40, "Makai Bhakri": 45, "Butter Roti": 30, "Butter Naan": 60},
    "🍚 Rice": {"Veg Biryani": 250, "Jeera Rice": 160, "Dal Khichdi": 200}
}
veg_data.update(common_extras)

nv_data = {
    "🔴 Starters": {"Chicken Lollipop": 280, "Chicken Tikka": 260, "Fish Fry": 350, "Chicken 65": 270, "Egg Chilli": 180},
    "🔴 Main Course": {"Butter Chicken": 420, "Mutton Rogan Josh": 550, "Chicken Curry": 380, "Egg Masala": 220, "Chicken Handi": 450},
    "🥖 Roti & Bhakri": {"Bajri Bhakri": 40, "Jowar Bhakri": 40, "Butter Naan": 60, "Keema Naan": 120},
    "🍚 Rice": {"Chicken Biryani": 350, "Mutton Biryani": 500, "Egg Biryani": 260}
}
nv_data.update(common_extras)

# --- 4. NAVIGATION & ADMIN LOGIN ---
st.sidebar.title("🔐 PATILWADA Control")
admin_key = st.sidebar.text_input("Admin Password", type="password")

# --- 5. ADMIN VIEW (Kitchen Dashboard) ---
if admin_key == "admin123":
    st.title("👨‍🍳 Kitchen Dashboard")
    if not st.session_state['all_orders']:
        st.info("No orders yet. Waiting for customers...")
    else:
        st.subheader("📋 Active Orders Table")
        df = pd.DataFrame(st.session_state['all_orders'])
        st.table(df) # Clean Table View
        
        st.divider()
        cols = st.columns(4)
        for i, order in enumerate(st.session_state['all_orders']):
            if cols[i % 4].button(f"Complete: Table {order['Table']}", key=f"done_{i}"):
                st.session_state['all_orders'].pop(i)
                st.rerun()

# --- 6. CUSTOMER VIEW (Menu) ---
else:
    st.markdown("<h1 style='text-align: center;'>PATILWADA ROYAL DINING</h1>", unsafe_allow_html=True)
    
    if 'section' not in st.session_state: st.session_state['section'] = None

    # Step A: Veg/Non-Veg Selection
    if st.session_state['section'] is None:
        c1, c2 = st.columns(2)
        if c1.button("🟢 PURE VEG MENU", use_container_width=True):
            st.session_state['section'] = "Veg"
            st.rerun()
        if c2.button("🔴 NON-VEG MENU", use_container_width=True):
            st.session_state['section'] = "Non-Veg"
            st.rerun()
    
    # Step B: Display Menu with Search & Bill
    else:
        if st.sidebar.button("⬅️ Change Category"):
            st.session_state['section'] = None
            st.rerun()

        search = st.text_input("🔍 Search for a dish...", "").lower()
        selected_items = []
        total_bill = 0
        menu_to_show = veg_data if st.session_state['section'] == "Veg" else nv_data
        
        st.header(f"{'🌿 Pure Veg' if st.session_state['section'] == 'Veg' else '🍖 Non-Veg'} Menu")

        for cat, items in menu_to_show.items():
            filtered = {k: v for k, v in items.items() if search in k.lower()}
            if filtered:
                st.subheader(f"--- {cat} ---")
                cols = st.columns(3)
                for idx, (item, price) in enumerate(filtered.items()):
                    if cols[idx % 3].checkbox(f"{item} (₹{price})", key=f"{item}_{idx}"):
                        selected_items.append(f"{item}")
                        total_bill += price

        # --- Order Summary in Sidebar ---
        st.sidebar.divider()
        st.sidebar.subheader("🛒 Order Summary")
        if selected_items:
            st.sidebar.write(", ".join(selected_items))
            st.sidebar.markdown(f"### Total: ₹{total_bill}")
            t_no = st.sidebar.text_input("Table Number:")
            if st.sidebar.button("Confirm Order 🚀"):
                if t_no:
                    st.session_state['all_orders'].append({
                        "Table": t_no, "Items": ", ".join(selected_items), "Bill": f"₹{total_bill}"
                    })
                    st.success("Order received! Preparing fresh at Patilwada.")
                    st.snow()
                    time.sleep(2)
                    st.session_state['section'] = None
                    st.rerun()
                else:
                    st.sidebar.error("Please enter Table No.")