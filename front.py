import gradio as gr
from app import read_root
def main():
    with gr.Blocks() as demo:
        gr.Markdown("## Welcome to the Gradio Interface")
        input_text = gr.Textbox(label="Enter your input:")
        output_text = gr.Textbox(label="Output:", interactive=False)
        submit_button = gr.Button("Submit")
        submit_button.click(fn=read_root, inputs=input_text, outputs=output_text)
    demo.launch()