# Study Buddy - Project 9
import gradio as gr
import fitz
from google import genai

API_KEY = "YOUR_API_KEY_HERE"
client = genai.Client(api_key=API_KEY)

def study_buddy(file, pasted_text, mode, question):
    text = ""
    if file is not None:
        doc = fitz.open(file.name)
        for page in doc:
            text += page.get_text() + "\n"
    if pasted_text:
        text += "\n" + pasted_text
    if len(text.strip()) < 20:
        return "Pehle PDF ya Text do!"
    if mode == "Summary":
        prompt = f"Iska easy summary banao:\n\n{text[:8000]}"
    elif mode == "Flashcards":
        prompt = f"Is se 10 flashcards banao:\n\n{text[:8000]}"
    elif mode == "Quiz":
        prompt = f"Is se 5 MCQs banao:\n\n{text[:8000]}"
    else:
        prompt = f"Is material se jawab do:\n{text[:8000]}\nQuestion: {question}"
    response = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
    return response.text

demo = gr.Interface(
    fn=study_buddy,
    inputs=[
        gr.File(label="PDF Upload Karo"),
        gr.Textbox(label="Ya Text Paste Karo", lines=6),
        gr.Radio(["Summary", "Flashcards", "Quiz", "Q&A Mode"], label="Kya Chahiye?", value="Summary"),
        gr.Textbox(label="Q&A ke liye Question")
    ],
    outputs=gr.Textbox(label="Result", lines=20),
    title="Study Buddy - Project 9"
)
demo.launch(share=True, debug=True)
