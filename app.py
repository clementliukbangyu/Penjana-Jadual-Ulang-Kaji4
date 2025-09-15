import streamlit as st
from schedule_generator import (
    parse_chosen_input,
    generate_weekly_schedule,
    kategori1_subjects,
    subject_options
)

st.set_page_config(page_title="Penjana Jadual Ulang Kaji", page_icon="📅", layout="centered")

st.title("📅 Penjana Jadual Ulang Kaji")

# Merge all subjects from kategori1 + subject_options, remove duplicates
all_subjects = sorted(set(kategori1_subjects + list(subject_options.values())))

# Sidebar or main form
with st.form("jadual_form"):
    study_hours = st.number_input("Jumlah jam belajar sehari", min_value=1.0, max_value=12.0, step=0.5, value=3.0)
    max_subjects = st.number_input("Bilangan subjek maksimum sehari", min_value=1, max_value=10, step=1, value=4)

    # Subject selector with difficulty sliders
    chosen_subjects = st.multiselect("Pilih subjek", all_subjects)
    difficulties = {}
    for subject in chosen_subjects:
        difficulties[subject] = st.slider(f"Kesukaran {subject}", 1, 5, 3)

    submit = st.form_submit_button("🚀 Jana Jadual")

# Generate schedule if submitted
if submit:
    if not chosen_subjects:
        st.error("Sila pilih sekurang-kurangnya satu subjek!")
    else:
        # Convert dict -> string format e.g. "Math=5, English=2"
        difficulty_str = ",".join([f"{s}={difficulties[s]}" for s in chosen_subjects])

        # Build a fake input string for parse_chosen_input
        chosen_input = ",".join(chosen_subjects)

        try:
            parsed = parse_chosen_input(chosen_input)
            # Add default difficulty if missing
            diff_map = {s: difficulties.get(s, 3) for s in parsed}
            jadual = generate_weekly_schedule(parsed, diff_map, study_hours, max_subjects)

            st.success("✅ Jadual berjaya dijana!")
            for day, info in jadual.items():
                st.subheader(day)
                for subj, v in info.items():
                    st.write(f"- **{subj}**: {v['minutes']} min ({v['hours']} jam)")
        except Exception as e:
            st.error(f"Ralat semasa menjana jadual: {e}")
