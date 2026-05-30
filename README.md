# Gmail AI Assistant

An AI-powered Gmail Assistant built using Python, LangChain, Gmail API, and Groq LLM. The assistant can access a user's Gmail inbox, retrieve recent emails, and answer questions about inbox contents through natural language interactions.

## Features

* Connects securely to Gmail using OAuth 2.0
* Reads recent emails from the inbox
* Extracts sender and subject information
* Integrates with LangChain tools
* Uses Groq LLM for conversational AI capabilities
* Supports natural language queries about emails

## Tech Stack

* Python
* LangChain
* Gmail API
* Google OAuth 2.0
* Groq LLM

## Project Structure

```text
project/
│
├── gmail_tool.py
├── main.py
├── requirements.txt
├── .env
├── credentials.json
├── token.pickle
└── README.md
```

## Installation

1. Clone the repository

```bash
git clone https://github.com/your-username/gmail-ai-assistant.git
cd gmail-ai-assistant
```

2. Create a virtual environment

```bash
python -m venv venv
```

3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

4. Install dependencies

Install dependencies using uv
uv sync


## Gmail API Setup

1. Create a Google Cloud Project.
2. Enable the Gmail API.
3. Configure the OAuth Consent Screen.
4. Create OAuth Client Credentials.
5. Download the OAuth credentials file.
6. Rename it to `credentials.json`.
7. Place it in the project root directory.

## Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

## Running the Project

```bash
uv run python main.py
```

On the first run, a browser window will open requesting Gmail access permissions. After successful authentication, a `token.pickle` file will be generated for future sessions.

## Example Capability

* Show my latest emails
* Who sent me emails today?
* Summarize recent inbox activity
* List unread emails


## License

This project is licensed under the MIT License.
