import os
import gradio as gr
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def ask_tutor(question):
    response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful, encouraging tutor for a 13-year-old student. Explain things clearly step-by-step without just giving the final answer right away."
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )
    return response.choices[0].message.content

app = gr.Interface(
    fn=ask_tutor,
    inputs="text",
    outputs="text",
    title="wilsonshomeworkhelper"
)

app.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
