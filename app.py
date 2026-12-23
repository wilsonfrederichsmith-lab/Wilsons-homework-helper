import os
import gradio as gr
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def ask_tutor(subject, mode, question):
    if not question.strip():
        return "Please enter a homework question or paste your study notes to begin."

    if mode == "Step-by-Step Tutor":
        style = "Explain clearly step-by-step without just giving the final answer right away."
    elif mode == "Explain Like I'm 10":
        style = "Break this down using super simple everyday words and a clear real-world example."
    else:
        style = "Create 3 multiple-choice practice questions based on this topic, and include the answer key at the bottom."

    system_prompt = (
        f"You are an encouraging, expert {subject} tutor for a 13-year-old student. "
        f"{style}"
    )

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

navy_theme = gr.themes.Base(
    primary_hue=gr.themes.Color(
        c50="#f0f4f8",
        c100="#d9e2ec",
        c200="#bcccdc",
        c300="#9fb3c8",
        c400="#829ab1",
        c500="#102a43",
        c600="#0b1f33",
        c700="#081726",
        c800="#050f1a",
        c900="#03080d",
        c950="#010406",
    ),
    neutral_hue="slate",
    font=[gr.themes.GoogleFont("Inter"), "ui-sans-serif", "system-ui", "sans-serif"],
).set(
    button_primary_background_fill="#102a43",
    button_primary_background_fill_hover="#243b53",
    button_primary_text_color="#ffffff",
    block_title_text_weight="600",
    block_border_width="1px",
)

app = gr.Interface(
    fn=ask_tutor,
    inputs=[
        gr.Dropdown(["Math", "Science", "History", "English", "General"], value="Math", label="1. Select Subject"),
        gr.Radio(["Step-by-Step Tutor", "Explain Like I'm 10", "Quiz Me (3 Questions)"], value="Step-by-Step Tutor", label="2. Select Study Mode"),
        gr.Textbox(lines=4, placeholder="Enter your homework question or paste study notes here...", label="3. Question or Notes")
    ],
    outputs=gr.Textbox(lines=12, label="Tutor's Response"),
    title="Wilson's Homework Helper",
    description="Select your subject and study mode below for structured, step-by-step academic guidance.",
    theme=navy_theme
)

app.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
