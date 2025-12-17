TalentScout Hiring Assistant 🤖

Project Overview
This project is an AI-powered Hiring Assistant chatbot built for TalentScout, a fictional recruitment agency. 
The chatbot helps in initial candidate screening by collecting candidate details and asking technical questions 
based on the candidate’s declared tech stack.

Features
- Chat-based interface using Streamlit
- Collects candidate details step-by-step
- Generates technical interview questions based on tech stack
- Maintains conversation context
- Graceful exit handling
- Fallback mechanism when API quota is exceeded

Technologies Used
- Python
- Streamlit
- OpenAI API (GPT models)
- python-dotenv

How to Run the Project
1. Install Python
2. Install dependencies:
   pip install streamlit openai==0.28 python-dotenv
3. Create a .env file in the project folder and add:
   OPENAI_API_KEY=your_api_key_here
4. Run the app using:
   streamlit run app.py

Prompt Design
The chatbot uses a system prompt to guide the language model to:
- Act as a professional hiring assistant
- Ask questions one at a time
- Generate technical questions relevant to the candidate’s tech stack
- Stay focused on recruitment tasks

Data Privacy
- No sensitive data is permanently stored
- API keys are managed using environment variables
- The project follows basic data privacy best practices

Challenges Faced
- OpenAI API version changes were handled by pinning a stable version
- API quota limitations were handled using a fallback mechanism
- Conversation context was maintained using Streamlit session state

Demo
A short demo video demonstrates the chatbot functionality including:
- Information collection
- Technical question generation
- Graceful exit handling

Optional Enhancements
- Sentiment analysis integrated using TextBlob to gauge candidate emotions during the conversation.
  This provides additional insights into candidate confidence and engagement during initial screening.

Author
Anuj Oza

