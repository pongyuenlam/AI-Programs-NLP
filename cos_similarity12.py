from sentence_transformers import SentenceTransformer
import numpy as np
import gradio as gr
model = SentenceTransformer('BAAI/bge-m3')
sentences=[]
with open('sentences.txt', 'r', encoding='utf-8') as f:
    for line in f.readlines():
        if line.strip():
            sentences.append(line.strip())
print("Computing sentence embeddings...")
sentence_embeddings = model.encode(sentences)
print("Sentence embeddings computed.")

def find_answer(user_question):
    if not user_question.strip():
        return "Please enter a question.", "", ""
    question_embedding = model.encode(user_question)
    dot_product = np.dot(sentence_embeddings, question_embedding)
    dense_scores = dot_product / (np.linalg.norm(sentence_embeddings, axis=1) * np.linalg.norm(question_embedding))    
    ranked_indices = np.argsort(-dense_scores)
    top_index = ranked_indices[0]
    top_score = dense_scores[top_index]    
    if top_score > 0.5:
        return (
            f"Your question: {user_question}",
            f"Best match: sentence #{top_index} (score: {top_score:.3f})",
            sentences[top_index]
        )
    else:
        return "No sufficiently similar answer found.", "", ""

with gr.Blocks(title="Sentence Search") as demo:
    gr.Markdown("# Semantic Sentence Search")
    gr.Markdown("Enter your question to find the most similar sentence from sentences.txt")    
    with gr.Row():
        question_input = gr.Textbox(
            label="Your Question",
            lines=2
        )
    with gr.Row():
        question_output = gr.Textbox(label="Question", interactive=False)
        match_info = gr.Textbox(label="Match Info", interactive=False)
    answer_output = gr.Textbox(label="Answer", lines=3, interactive=False)
    submit_btn = gr.Button("Find Answer", variant="primary")
    submit_btn.click(
        fn=find_answer,
        inputs=question_input,
        outputs=[question_output, match_info, answer_output]
    )   
if __name__ == "__main__":
    demo.launch()

