# Groq LLM Chat Application

A simple Python application that uses the Groq API to interact with an LLM.

## Features

- Chat with an LLM
- Uses Groq API
- Loads API key from a .env file
- Interactive terminal chat

## Installation

### Clone the repository

```bash
git clone <repository_url>
cd Groq-LLM
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Add your API key

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

### Run the project

```bash
python app.py
```

Type `exit` to quit.