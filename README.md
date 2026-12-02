
# LLM File Assistant

## Project Overview

LLM File Assistant is a Python-based application that uses Large Language Models (LLMs) and function calling to perform file operations using natural language.

Users can read resumes, list files, search for keywords, and generate professional summaries through simple conversational commands.

## Learning Objectives

- Understand LLM function calling and tool usage.
- Implement structured tool interfaces.
- Perform file operations programmatically.
- Extract and search document content.
- Integrate Python tools with an LLM using OpenRouter.

## Technologies Used

- Python
- OpenRouter API
- OpenAI Python SDK
- PyPDF
- python-docx
- Visual Studio Code

## Project Structure

```text
LLM_File_Assistant/
│
├── fs_tools.py
├── llm_file_assistant.py
├── create_resumes.py
├── requirements.txt
├── README.md
│
├── resumes/
│   ├── resume.txt
│   ├── resume_john.txt
│   ├── resume_priya.txt
│   ├── resume_rahul.txt
│   └── resume_sneha.txt
│
└── output/
    └── arpita_summary.txt
```

## Features

### 1. Read Files
Reads PDF, TXT, and DOCX documents and returns extracted text and metadata.

### 2. List Files
Lists files in a directory with file name, size, and modification date. Supports extension filtering.

### 3. Write Files
Creates directories when needed and writes content into files.

### 4. Search Files
Performs case-insensitive keyword searches and returns matching lines with surrounding context.

### 5. LLM Integration
Uses LLM function calling to select and execute Python tools based on natural-language requests.

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd LLM_File_Assistant
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## API Configuration

This project uses OpenRouter.

Create an API key at:

https://openrouter.ai/

The application prompts for the API key when started. Never commit your API key to GitHub.

The configured model is a free model:

`liquid/lfm-3-1.7b:free`

Free model availability and rate limits may vary.

## Run the Application

```bash
python llm_file_assistant.py
```

## Example Commands

Read a resume:

```text
Read resumes/resume.txt
```

List resumes:

```text
List all files in the resumes folder
```

Search for a skill:

```text
Find resumes mentioning Java in the resumes folder
```

Generate a summary:

```text
Read resumes/resume.txt and create a short professional summary in output/arpita_summary.txt
```

## Project Deliverables

- Python source code
- File operation tools
- LLM integration
- Sample resume documents
- Project documentation
