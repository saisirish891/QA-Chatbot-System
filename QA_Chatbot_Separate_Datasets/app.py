import streamlit as st
from backend.ir_qa import IRFactoidQA
from backend.knowledge_qa import KnowledgeQA
from backend.chatbot import SimpleChatbot
from backend.evaluation import evaluate_all

st.set_page_config(page_title="QA & Chatbot System", page_icon="🤖", layout="wide")

@st.cache_resource
def load_systems():
    return (
        IRFactoidQA("data/ir_factoid_dataset.json"),
        KnowledgeQA("data/knowledge_base.json"),
    )

ir, kb = load_systems()

if "chatbot" not in st.session_state:
    st.session_state.chatbot = SimpleChatbot(ir, kb)

st.title("🤖 QA & Chatbot System")
st.caption("Separate IR-based Factoid QA + Knowledge-based QA + Dialogue Management")

tab1, tab2, tab3, tab4 = st.tabs([
    "🔎 IR-Based Factoid QA",
    "🧠 Knowledge-Based QA",
    "💬 Chatbot",
    "📊 Evaluation"
])

with tab1:
    st.header("IR-Based Factoid Question Answering")
    q = st.text_input("Enter an IR question", placeholder="Who developed Python?")
    if st.button("Retrieve & Answer", key="ir_btn", type="primary"):
        if q.strip():
            result = ir.answer(q)
            st.success(result["answer"])
            st.write(f"**Confidence:** {result['confidence']:.2f}")
            st.write("**Method:** Passage retrieval + factoid extraction")
            st.subheader("Retrieved passages")
            for p in result["passages"]:
                st.info(f"**{p['title']}** — {p['text']}")
        else:
            st.warning("Enter a question.")

with tab2:
    st.header("Knowledge-Based Question Answering")
    q = st.text_input("Enter a knowledge question", placeholder="What is the capital of India?")
    if st.button("Query Knowledge Base", key="kb_btn", type="primary"):
        if q.strip():
            result = kb.answer(q)
            st.success(result["answer"])
            st.write(f"**Confidence:** {result['confidence']:.2f}")
            st.write("**Method:** Structured subject-relation-object lookup")
            st.write(f"**Subject:** {result.get('subject', '—')}")
            st.write(f"**Relation:** {result.get('relation', '—')}")
            st.write(f"**Object:** {result.get('object', '—')}")
        else:
            st.warning("Enter a question.")

with tab3:
    st.header("Simple Dialogue Management")
    for msg in st.session_state.chatbot.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    user_msg = st.chat_input("Type a message...")
    if user_msg:
        st.session_state.chatbot.messages.append({"role": "user", "content": user_msg})
        response = st.session_state.chatbot.respond(user_msg)
        st.session_state.chatbot.messages.append({"role": "assistant", "content": response})
        st.rerun()

with tab4:
    st.header("Evaluation Summary")
    results = evaluate_all(ir, kb)
    c1, c2, c3 = st.columns(3)
    c1.metric("IR Exact Match", f"{results['ir_exact_match']:.1%}")
    c2.metric("Knowledge Exact Match", f"{results['kb_exact_match']:.1%}")
    c3.metric("Overall Accuracy", f"{results['overall_accuracy']:.1%}")
    st.subheader("IR Evaluation")
    st.dataframe(results["ir_details"], use_container_width=True)
    st.subheader("Knowledge Evaluation")
    st.dataframe(results["kb_details"], use_container_width=True)
