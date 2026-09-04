import gradio as gr
from transformers import pipeline

print("Model load ho raha hai...")
generator = pipeline("text-generation", model="Qwen/Qwen2.5-1.5B-Instruct")

def explain_code(code):
    prompt = f"Explain this Python code in simple beginner-friendly language:\n{code}"
    result = generator(prompt, max_new_tokens=150)
    return result[0]["generated_text"]

app = gr.Interface(
    fn=explain_code,
    inputs=gr.Textbox(lines=10, placeholder="Apna Python code yaha paste karo..."),
    outputs=gr.Textbox(lines=10, label="Explanation"),
    title="AI Code Explainer",
    description="Apna Python code paste karo, AI simple bhasha mein explain karega"
)

app.launch()