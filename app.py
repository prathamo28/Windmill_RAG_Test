import streamlit as st
from rag import load_chain, query

st.set_page_config(
    page_title="Windmill Digital Assistant",
    page_icon="💨",
    layout="centered",
)

st.title("💨 Windmill Digital Assistant")
st.caption("Ask anything about Windmill Digital's services, approach, and expertise.")

@st.cache_resource(show_spinner="Loading knowledge base...")
def get_chain():
    return load_chain()

chain = get_chain()

question = st.chat_input("Ask a question about Windmill Digital...")

if question:
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = query(chain, question)

        st.write(result["answer"])

        if result["sources"]:
            st.markdown("**Sources:**")
            for source in result["sources"]:
                st.markdown(f"- [{source}]({source})")
