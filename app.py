import os
import gradio as gr
from groq import Groq

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def ask_tutor(subject, mode, question):
    if not question.strip():
        return "Type a homework question or paste your notes first!"

    if mode == "Step-by-Step Tutor":
        style = "Explain clearly step-by-step without just giving the final answer right away."
    elif mode == "Explain Like I'm 10":
        style = "Break this down using super simple everyday words and a fun real-world example."
    else:
        style = "Create 3 multiple-choice practice questions based on this topic, and put the answer key at the very bottom."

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

app = gr.Interface(
    fn=ask_tutor,
    inputs=[
        gr.Dropdown(["Math", "Science", "History", "English", "General"], value="Math", label="1. Pick Your Subject"),
        gr.Radio(["Step-by-Step Tutor", "Explain Like I'm 10", "Quiz Me (3 Questions)"], value="Step-by-Step Tutor", label="2. Choose Study Mode"),
        gr.Textbox(lines=4, placeholder="Type your homework question or paste your class notes here...", label="3. Your Question or Notes")
    ],
    outputs=gr.Textbox(lines=10, label="Tutor's Response"),
    title="Wilson's Homework Helper!",
    description="Pick your subject and study mode below to get step-by-step help or practice quizzes.",
    theme=gr.themes.Soft()
)

app.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
