import streamlit as st

from ollama_client import OllamaClient
from hardware import get_hardware_info



# Page configuration


st.set_page_config(
    page_title="Local SLM Lab",
    page_icon="🤖",
    layout="wide"
)



# Initialize Ollama client


client = OllamaClient()



# Title


st.title("🤖 Local SLM Lab")

st.write(
    "Run Small Language Models locally using Ollama "
    "and compare their inference performance."
)



# Check Ollama


if not client.is_available():

    st.error(
        "Ollama is not running. Please start Ollama "
        "and refresh this page."
    )

    st.code("ollama serve")

    st.stop()



# Sidebar - Hardware


st.sidebar.header("Hardware")

hardware = get_hardware_info()

for key, value in hardware.items():

    st.sidebar.write(f"**{key}:**")

    st.sidebar.code(
        str(value)
    )



# Get installed models


models = client.get_models()


if not models:

    st.warning(
        "No Ollama models are installed."
    )

    st.code(
        "ollama pull llama3.2:3b\n"
        "ollama pull qwen3:4b\n"
        "ollama pull gemma3:4b"
    )

    st.stop()



# Model selection


st.subheader("Model")

selected_model = st.selectbox(
    "Choose a local model",
    models
)



# Prompt


st.subheader("Prompt")

prompt = st.text_area(
    "Enter your prompt",
    height=150,
    placeholder="Ask something to your local model..."
)



# Generation settings


col1, col2, col3 = st.columns(3)


with col1:

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.2,
        step=0.1
    )


with col2:

    max_tokens = st.slider(
        "Maximum output tokens",
        min_value=64,
        max_value=1024,
        value=256,
        step=64
    )


with col3:

    context_size = st.select_slider(
        "Context size",
        options=[
            2048,
            4096,
            8192,
            16384
        ],
        value=4096
    )



# Generate


if st.button(
    "Generate Response",
    type="primary"
):

    if not prompt.strip():

        st.warning(
            "Please enter a prompt."
        )

        st.stop()


    with st.spinner(
        f"Running {selected_model} locally..."
    ):

        try:

            result = client.generate(
                model=selected_model,
                prompt=prompt,
                temperature=temperature,
                max_tokens=max_tokens,
                context_size=context_size
            )


            
            # Response
            

            response = result.get(
                "message",
                {}
            ).get(
                "content",
                ""
            )


            st.subheader("Response")

            st.write(response)


            
            # Metrics
            

            total_duration = (
                result.get(
                    "total_duration",
                    0
                ) / 1e9
            )

            load_duration = (
                result.get(
                    "load_duration",
                    0
                ) / 1e9
            )

            prompt_duration = (
                result.get(
                    "prompt_eval_duration",
                    0
                ) / 1e9
            )

            generation_duration = (
                result.get(
                    "eval_duration",
                    0
                ) / 1e9
            )


            prompt_tokens = result.get(
                "prompt_eval_count",
                0
            ) or 0


            generated_tokens = result.get(
                "eval_count",
                0
            ) or 0


            prompt_tokens_per_second = (
                prompt_tokens / prompt_duration
                if prompt_duration > 0
                else 0
            )


            generation_tokens_per_second = (
                generated_tokens / generation_duration
                if generation_duration > 0
                else 0
            )


            
            # Display metrics
            

            st.subheader(
                "Inference Performance"
            )


            m1, m2, m3, m4 = st.columns(4)


            m1.metric(
                "Total Latency",
                f"{total_duration:.2f} s"
            )


            m2.metric(
                "Load Time",
                f"{load_duration:.2f} s"
            )


            m3.metric(
                "Generated Tokens",
                generated_tokens
            )


            m4.metric(
                "Generation Speed",
                f"{generation_tokens_per_second:.2f} tok/s"
            )


            st.caption(
                f"Prompt processing speed: "
                f"{prompt_tokens_per_second:.2f} tokens/s"
            )


            st.info(
                "Hardware placement can be verified with "
                "`ollama ps` while the model is loaded."
            )


        except Exception as e:

            st.error(
                "Generation failed."
            )

            st.exception(e)