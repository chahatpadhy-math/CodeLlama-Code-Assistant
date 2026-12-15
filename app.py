import streamlit as st
from assistant import CodeLlamaAssistant, OllamaConnectionError

st.set_page_config(page_title="CodeLlama Code Assistant", page_icon="💻", layout="wide")
st.title("💻 CodeLlama Code Assistant")
st.caption("A local coding assistant powered by CodeLlama through Ollama.")

with st.sidebar:
    st.header("Settings")
    model = st.text_input("Ollama model", value="codellama:7b")
    st.caption("Make sure this model is downloaded and Ollama is running.")
    st.markdown("---")
    st.write("**Available task types**")
    st.write("• Generate Code\n• Explain Code\n• Debug Code\n• Optimize Code")

task = st.selectbox(
    "Choose task type",
    ["Generate Code", "Explain Code", "Debug Code", "Optimize Code"],
)
user_text = st.text_area(
    "Enter your prompt or paste your code",
    height=230,
    placeholder="Example: Write a Python function to check whether a number is prime.",
)

if st.button("Run CodeLlama", type="primary", use_container_width=True):
    if not user_text.strip():
        st.warning("Please enter a prompt or code first.")
    else:
        try:
            assistant = CodeLlamaAssistant(model=model)
            with st.spinner("CodeLlama is preparing a response..."):
                answer = assistant.run(task, user_text)
            st.subheader("CodeLlama response")
            st.code(answer, language="text")
        except OllamaConnectionError as exc:
            st.error(str(exc))
        except Exception as exc:
            st.error(f"Something went wrong: {exc}")

st.markdown("---")
st.caption("Runs locally. Your prompt is sent to the Ollama service on this computer.")
