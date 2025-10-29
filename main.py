import openai
from src.RAG.rag import RAG

def main():
    client = openai.OpenAI(
        base_url="http://localhost:8000/v1",
        api_key="api_key_eka_push_kara"  
    )

    rag = RAG()

    print("Welcome to the Q&A bot. Type 'exit' to quit.")

    GREETINGS = ["hi", "hello", "hey", "greetings", "sup"]

    while True:
        user_question = input("\nYou: ")
        if user_question.lower() == 'exit':
            break

        if user_question.lower() in GREETINGS:
            print("Bot: Hello! How can I help you today?")
            continue
            
        context = rag.get_best_answer(user_question)
        
        prompt = f"""You are a knowledgeable assistant helping users with their questions. You have access to relevant context from a knowledge base.

Instructions:
- If the context below is relevant to the question, use it to provide an accurate, direct answer.
- If the context is not relevant or insufficient, politely acknowledge this and provide a helpful general response based on your knowledge.
- Be concise, friendly, and conversational in your responses.
- Do not explain your thought process or mention the context explicitly.

Context from knowledge base:
{context}

User's question: {user_question}

Your response:"""

        try:
            response = client.chat.completions.create(
                model="unsloth/Qwen3-1.7B-unsloth-bnb-4bit",
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                stop=["<|im_end|>","<|endoftext|>"]
            )

            bot_response = response.choices[0].message.content
            if "<think>" in bot_response and "</think>" in bot_response:
                bot_response = bot_response.split("</think>")[-1].strip()
            print(f"Bot: {bot_response}")

        except Exception as e:
            print(f"An error occurred: {e}")
            print("Please ensure your local vLLM server is running and accessible at http://localhost:8000.")

if __name__ == "__main__":
    main()

