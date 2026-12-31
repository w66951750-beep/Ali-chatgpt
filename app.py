import os
import gradio as gr
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])

def jawab_do(message, history):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": "Aap ek helpful aur intelligent assistant hain. Har sawal ka sahi aur mukammal jawab dein."},
            {"role": "user", "content": message}
        ]
    )
    return response.choices[0].message.content

demo = gr.ChatInterface(
    fn=jawab_do,
    title="🤖 Ali ChatGPT",
    description="Kuch bhi poochein - AI jawab dega!",
    examples=["AI kya hai?", "Mujhe ek joke sunao"]
)

port = int(os.environ.get("PORT", 7860))
demo.launch(server_name="0.0.0.0", server_port=port)