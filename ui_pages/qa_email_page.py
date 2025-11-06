import gradio as gr

def create_qa_email_page():
    with gr.Column():
        with gr.Tab("Query Review"): 
            gr.Markdown("## QA Email Page")
            gr.Textbox(label="Enter your question about emails")
            gr.Button("Submit")
        with gr.Tab("Email Summary"):
            gr.Markdown("## Email Summary Page")
            gr.Textbox(label="Enter email content to summarize")
            gr.Button("Summarize")