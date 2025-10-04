import os
import openai
import json
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI  # Updated import
from langchain.schema import HumanMessage, SystemMessage
from langchain.callbacks.tracers.langchain import LangChainTracer
from langchain.callbacks.manager import CallbackManager

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Set up OpenAI API key
openai.api_key = os.getenv("OPENAI_API_KEY")

# Set up LangSmith
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_ENDPOINT"] = "https://api.smith.langchain.com"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
os.environ["LANGCHAIN_PROJECT"] = "customer-support-chatbot"

# Initialize LangChain tracer
tracer = LangChainTracer()
callback_manager = CallbackManager([tracer])

# Initialize LangChain ChatOpenAI model with LangSmith tracing
chat = ChatOpenAI(
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    callback_manager=callback_manager,
    model="gpt-3.5-turbo",
    temperature=0
)

# Load FAQs
with open('faq.json', 'r') as f:
    faq_data = json.load(f)

def find_faq_answer(user_question):
    """Find if the user's question matches any FAQ and return the answer and confidence."""
    for faq in faq_data['faqs']:
        # Simple matching - in a real app, you might use more sophisticated NLP
        if faq['question'].lower() in user_question.lower() or user_question.lower() in faq['question'].lower():
            return faq['answer'], 0.9  # High confidence for FAQ matches
    return None, 0

def get_openai_response(user_message):
    """Get response from OpenAI API and estimate confidence."""
    try:
        # Use LangChain's ChatOpenAI with LangSmith tracing
        response = chat([
            SystemMessage(content="You are a helpful customer support assistant. Answer the user's question accurately and concisely."),
            HumanMessage(content=user_message)
        ])
        
        bot_response = response.content
        
        # Simple confidence estimation based on response characteristics
        # In a real app, you might use a more sophisticated method
        confidence = 0.7  # Default confidence
        
        # Increase confidence if the response is concise and to the point
        if len(bot_response.split()) < 50:
            confidence += 0.1
            
        # Increase confidence if the response doesn't contain uncertainty indicators
        uncertainty_indicators = ["I'm not sure", "I don't know", "probably", "might", "perhaps", "maybe"]
        if not any(indicator in bot_response.lower() for indicator in uncertainty_indicators):
            confidence += 0.1
            
        # Cap confidence at 0.95 for non-FAQ responses
        confidence = min(confidence, 0.95)
        
        return bot_response, confidence
    
    except Exception as e:
        return f"Error: {str(e)}", 0

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['GET'])
def chat_page():
    return render_template('chat.html')

@app.route('/api/chat', methods=['POST'])
def chat_api():
    user_message = request.json.get('message')
    
    if not user_message:
        return jsonify({"error": "No message provided"}), 400
    
    try:
        # First, check if the question matches any FAQ
        faq_answer, faq_confidence = find_faq_answer(user_message)
        
        if faq_answer:
            response_data = {
                "answer": faq_answer,
                "confidence": faq_confidence
            }
        else:
            # If no FAQ match, use OpenAI API
            answer, confidence = get_openai_response(user_message)
            response_data = {
                "answer": answer,
                "confidence": confidence
            }
        
        # Add escalation note if confidence is low
        if response_data["confidence"] < 0.6:
            response_data["note"] = "Escalate to human"
        
        return jsonify(response_data)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Updated to run on 0.0.0.0 to be accessible from Docker
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')