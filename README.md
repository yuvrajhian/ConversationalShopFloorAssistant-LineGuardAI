
# LineGuard AI MVP

## Start vLLM
python -m vllm.entrypoints.openai.api_server --model Qwen/Qwen3-4B-Instruct --host 0.0.0.0 --port 8000

## Build Index
python scripts/02_build_index.py

## Run UI
streamlit run app/streamlit_app.py
