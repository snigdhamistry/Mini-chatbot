# Mini Chatbot 🤖

A very simple AI chatbot built using Python, LangChain, and OpenRouter. It allows users to interact with an AI model through the terminal.

Users can choose between three conversation modes:

- **Funny Mode:** Responds in a humorous and funny personality.
- **Angry Mode:** Responds in an angry and rude personality.
- **Sad Mode:** Responds in a sad personality.

## Technologies Used

- Python
- LangChain
- OpenRouter API
- UV
- python-dotenv

## Getting Started

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd Mini chatbot
```

### 2. Create a virtual environment

```bash
uv venv
```

### 3. Activate the environment

For Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 5. Configure your API key

Create a `.env` file in the project directory and add your OpenRouter API key:

```env
OPENROUTER_API_KEY=your_api_key_here
```

### 6. Run the chatbot

```bash
python chatbot.py
```

Choose your preferred conversation mode and start chatting!

To exit the chatbot, enter `0`.

