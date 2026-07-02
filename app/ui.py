import streamlit as st
from app.ingestion import process_all_docs
from app.vector_store import build_vector_store, query_vector
from app.chain import answer

st.set_page_config(page_title="Document Intelligence", page_icon="📄")
st.title("📄 Document Intelligence")
st.subheader("Ask questions across your documents")

# Session state to store vector store
if "store_built" not in st.session_state:
    st.session_state.store_built = False

# Sidebar — document upload section
with st.sidebar:
    st.header("📁 Documents")
    st.info("Place your PDFs in the data/documents/ folder")
    
    if st.button("Load Documents"):
        with st.spinner("Processing documents..."):
            all_chunks = process_all_docs("data/documents")
            build_vector_store(all_chunks)
            st.session_state.store_built = True
            st.success(f"Loaded successfully!")

# Main area — query section
if st.session_state.store_built:
    st.divider()
    query = st.text_input("💬 Ask a question about your documents:")
    
    if st.button("Get Answer"):
        if query:
            with st.spinner("Searching..."):
                results = query_vector(query)
                response = answer(results, query)
            
            st.subheader("Answer:")
            st.write(response)
            
            with st.expander("📚 Source chunks used:"):
                for r in results:
                    st.markdown(f"**Source:** {r['source']} | **Score:** {r['score']}")
                    st.text(r['text'][:300])
                    st.divider()
else:
    st.info("👈 Click 'Load Documents' in the sidebar to get started")
