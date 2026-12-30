import streamlit as st
import pandas as pd
from logic_engine import process_command

st.set_page_config(
    page_title="CMOS AI EDA",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ CMOS AI EDA")
st.subheader("Intelligent CMOS Circuit Design & Simulation")

st.markdown(
    "Describe your digital circuit in simple English. "
    "The logic engine will interpret supported MUX requests."
)

st.sidebar.title("Design Settings")

voltage = st.sidebar.selectbox(
    "Supply Voltage (V)",
    [1.2, 1.5, 1.8, 2.5, 3.3],
    index=2
)

category = st.sidebar.selectbox(
    "Circuit Category",
    ["Automatic Detection", "Multiplexers"]
)

st.sidebar.info("Simulation engine: ngspice")

st.divider()

st.header("🤖 AI Circuit Assistant")

command = st.text_area(
    "Describe your circuit:",
    placeholder="Create an 8:1 CMOS multiplexer with 1.8V supply.",
    height=100
)

if st.button("⚡ Generate Circuit", type="primary"):

    if not command.strip():
        st.warning("Please enter a circuit request.")

    else:
        try:
            design, table = process_command(command)

            st.success("MUX logic generated successfully!")

            st.header("Circuit Specifications")

            col1, col2, col3 = st.columns(3)

            col1.metric("MUX Size", f"{design['size']}:1")
            col2.metric("Data Inputs", design["size"])
            col3.metric("Select Lines", design["select_count"])

            st.subheader("Generated Boolean Expression")

            st.code(
                f"Y = {design['expression']}",
                language="text"
            )

            st.subheader("Select Line Information")
            st.write(", ".join(design["select_lines"]))

            st.subheader("MUX Selection Table")

            st.dataframe(
                pd.DataFrame(table),
                use_container_width=True,
                hide_index=True
            )

            st.info(
                "Logic generation complete. "
                "CMOS transistor synthesis and ngspice simulation "
                "will be connected in the next stages."
            )

        except ValueError as error:
            st.error(str(error))

st.divider()

st.header("Design Workspace")

tab1, tab2, tab3, tab4 = st.tabs(
    ["Logic Design", "CMOS Schematic", "Simulation", "Verification"]
)

with tab1:
    st.write("Generated Boolean logic will be displayed above.")

with tab2:
    st.write("Transistor-level CMOS schematic: upcoming stage.")

with tab3:
    st.write("ngspice waveforms: upcoming stage.")

with tab4:
    st.write("Truth-table verification: upcoming stage.")

st.caption("CMOS AI EDA | Educational VLSI Design Project")