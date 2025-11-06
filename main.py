import gradio as gr
from fastapi import FastAPI
from frontend_worker import create_ui_pages
import uvicorn

app = FastAPI()

with gr.Blocks() as demo:
    create_ui_pages()

app = gr.mount_gradio_app(app, demo, path="/home", root_path="/home")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)


# uvicorn main:app --host 0.0.0.0 --port 8000 --reload
