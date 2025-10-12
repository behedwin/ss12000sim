import streamlit as st
from util import today, gen_id
from gen import main as gen_data_main

def load_ui_gendata(db):
    with st.expander("Generera exempeldata", expanded=True):
        st.write("Ange parametrar för demo-data")
        with st.form("gendata_form"):
            num_orgs = st.number_input("Antal organisationer", min_value=1, value=3, max_value=90)
            num_persons_per_org = st.number_input("Antal personer per organisation", min_value=1, value=20, max_value=3000)
            num_enrolments_per_org = st.number_input("Antal elever per organisation", min_value=1, value=10, max_value=3000)
            num_duties_per_org = st.number_input("Antal personal/duties per organisation", min_value=1, value=10, max_value=3000)
            num_classes_per_org = st.number_input("Antal klasser per organisation", min_value=1, value=5)
            num_teaching_groups_per_org = st.number_input("Antal undervisningsgrupper per organisation", min_value=1, value=5)
            students_per_group = st.number_input("Elever per grupp", min_value=1, value=5)
            teachers_per_group = st.number_input("Lärare per grupp", min_value=1, value=1)
            
            submitted = st.form_submit_button("Generera data")
            
            if submitted:
                st.session_state.gendata_params = {
                    "num_orgs": num_orgs,
                    "num_persons_per_org": num_persons_per_org,
                    "num_enrolments_per_org": num_enrolments_per_org,
                    "num_duties_per_org": num_duties_per_org,
                    "num_classes_per_org": num_classes_per_org,
                    "num_teaching_groups_per_org": num_teaching_groups_per_org,
                    "students_per_group": students_per_group,
                    "teachers_per_group": teachers_per_group
                }
                st.success("Parametrar sparade!")

                gen_data_main(db,num_orgs,num_persons_per_org,num_enrolments_per_org,num_duties_per_org,num_classes_per_org,num_teaching_groups_per_org,students_per_group,teachers_per_group)



