import json
import numpy as np
import openai
import os
from dotenv import load_dotenv

load_dotenv()

class RAG:
    def __init__(self, data_path='src/RAG/data/data.json'):
        self.data = self._load_data(data_path)
        self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.qa_pairs = self.data.get('qa_pairs', [])
        if not self.qa_pairs:
            raise ValueError("No QA pairs found in the data file.")
        
        self.question_embeddings = self._get_embeddings([pair['question'] for pair in self.qa_pairs])

    def _load_data(self, data_path):
        with open(data_path, 'r') as f:
            return json.load(f)

    def _get_embeddings(self, texts):
        response = self.client.embeddings.create(
            input=texts,
            model="text-embedding-3-small"
        )
        return np.array([item.embedding for item in response.data])

    def _cosine_similarity(self, vec1, vec2):
        return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

    def get_best_answer(self, user_question):
        user_question_embedding = self._get_embeddings([user_question])[0]
        
        similarities = [self._cosine_similarity(user_question_embedding, q_embedding) for q_embedding in self.question_embeddings]
        
        best_match_index = np.argmax(similarities)
        
        return self.qa_pairs[best_match_index]['answer']

if __name__ == '__main__':
    rag = RAG()
    user_question = "What is the industry placement program at IIT Sri Lanka?"
    answer = rag.get_best_answer(user_question)
    print(f"Question: {user_question}")
    print(f"Answer: {answer}")

    user_question = "What scholarships are available?"
    answer = rag.get_best_answer(user_question)
    print(f"Question: {user_question}")
    print(f"Answer: {answer}")
