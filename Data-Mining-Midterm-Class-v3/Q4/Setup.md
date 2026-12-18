# Sarv v3 · Start here

## Recommended free local setup

The following tools are suggestions. You may choose a stronger local model, another embedding model or a different persistent vector database. Document your choices and keep inference local. No API key, paid service or cloud account is required.

- Embeddings · [multilingual-e5-small (ONNX)](https://huggingface.co/intfloat/multilingual-e5-small) with [ONNX Runtime](https://onnxruntime.ai/docs/get-started/with-python.html)
- Vector database · [Qdrant Local](https://github.com/qdrant/qdrant-client) in persistent mode
- Generation · [Qwen3-1.7B Q8_0 (GGUF)](https://huggingface.co/Qwen/Qwen3-1.7B-GGUF) with [llama-cpp-python](https://github.com/abetlen/llama-cpp-python)

## Installation

1. Extract the outer ZIP to a writable folder. Open Question.md and Format.md. Keep Dataset.zip intact and Bonus.json beside Q4-RAG.ipynb. The reference commands below are optional if you use your own local stack.
2. Use Python 3.12 and a Jupyter frontend. Select a kernel that has your inference packages installed. The installation commands below target Apple Silicon with Metal. On Windows or CPU-only systems, see the platform notes below before running the commands. The supplied versions reflect the tested environment. The reference generator is Qwen3-1.7B-Q8_0.  Document substitutions. Use cosine retrieval.
3. The first download needs internet and curl. Run the commands from Q4. Allow about 2.32 GB for the optional reference weights plus space for packages and an index copy. The script checks SHA-256 hashes. If weights are already cached, copy the three files named in weights.json into models/ and run the script to verify. No tokens or accounts are needed. All inference must work offline after setup.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/metal
python download_models.py
python -m ipykernel install --user --name sarv-v3 --display-name "Sarv v3"
```

Open Q4-RAG.ipynb in a Jupyter frontend and select Sarv v3. A standalone JupyterLab installation is optional. To install it into this environment, run python -m pip install jupyterlab and then python -m jupyterlab. On Windows activate .venv with .venv\\Scripts\\activate.bat in Command Prompt. On CPU-only systems omit the Metal index, use a CPU-compatible llama-cpp-python installation and set n_gpu_layers=0. A source build may require CMake and a C++ compiler. The exact Metal wheel is for Apple Silicon only. You can substitute another local generator if needed.

Reference files are multilingual-e5-small (ONNX and tokenizer) and Qwen3-1.7B Q8_0 (GGUF). The model manifest records exact revisions. Do not mix different weights under the provided filenames.

4. Save the executed notebook with all outputs after a clean restart and full run. Follow the submission instructions on page 1 of the exam.
