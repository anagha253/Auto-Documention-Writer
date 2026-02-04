# PDF Document Processor and Manifest Generator

## Project Title: PDF Document Processor and Manifest Generator

## Overview

This project provides a Python script designed to automate the process of extracting text from PDF documents, splitting the extracted text into smaller, manageable chunks, and generating a structured manifest file. The manifest file, in JSON format, contains essential metadata about the processed PDF, specifically its original filename and the total number of text chunks generated. This utility is particularly useful for preparing large documents for further processing, such as indexing for search, feeding into Large Language Models (LLMs), or building Retrieval Augmented Generation (RAG) systems.

## Why this project

Processing large PDF documents as a single block of text can be inefficient and often impractical for many applications. This project addresses several common challenges:

1.  **Handling Large Documents:** Large PDFs can contain vast amounts of text, making them difficult to process directly by systems with token limits or memory constraints.
2.  **Contextual Chunking:** For tasks like question-answering or information retrieval, it's crucial to break down documents into smaller, contextually relevant chunks. This project uses a recursive text splitter to achieve this, ensuring that chunks maintain some overlap to preserve context across boundaries.
3.  **Metadata Tracking:** When dealing with multiple documents or complex pipelines, knowing basic information like the original filename and how many chunks a document was broken into is vital for tracking, debugging, and managing data. The manifest file provides this summary efficiently.
4.  **Foundation for Advanced AI Applications:** By pre-processing PDFs into chunks and providing a manifest, this script lays the groundwork for building more sophisticated AI applications, such as vector database indexing for semantic search, or preparing data for fine-tuning LLMs.

## Technologies Used

*   **Python 3.x:** The core programming language.
*   **PyPDF2:** A pure-Python library for PDF operations, used here for reading and extracting text from PDF files.
*   **langchain-text-splitters:** A library providing various text splitting strategies, specifically `RecursiveCharacterTextSplitter` for intelligent text chunking.
*   **Pydantic:** A data validation and settings management library, used to define the structure of the manifest data model, ensuring type safety and easy serialization to JSON.
*   **os (built-in Python module):** Used for interacting with the operating system, specifically for path manipulation (e.g., extracting filenames).

## How it works

The script operates through a series of well-defined functions, each responsible for a specific part of the PDF processing pipeline:

1.  **`Manifest` Class (Pydantic Model):**
    *   **Purpose:** Defines the data structure for the manifest file.
    *   **Details:** It's a `Pydantic.BaseModel` with two fields: `file_name` (string) to store the original name of the PDF, and `chunks_len` (integer) to store the total count of text chunks generated from the PDF. This ensures a consistent and easily serializable format for the manifest.

2.  **`readpdf(file)` Function:**
    *   **Purpose:** Extracts all textual content from a given PDF file.
    *   **Details:**
        *   Takes a `file` path (or file-like object) as input.
        *   Initializes a `PdfReader` object from `PyPDF2` to open the PDF.
        *   Iterates through each page of the PDF document.
        *   For every page, it calls `page.extract_text()` to retrieve the text content.
        *   Concatenates all extracted text into a single, large string.
        *   Returns the complete text content of the PDF.

3.  **`process_text(text)` Function:**
    *   **Purpose:** Splits a large string of text into smaller, overlapping chunks.
    *   **Details:**
        *   Takes a `text` string (typically the full content of a PDF) as input.
        *   Initializes a `RecursiveCharacterTextSplitter` from `langchain_text_splitters`. This splitter attempts to split text using a list of characters (like `\n\n`, `\n`, ` `) in order, trying to keep sentences and paragraphs together.
        *   It's configured with:
            *   `chunk_size=1000`: Each chunk will aim to be approximately 1000 characters long.
            *   `chunk_overlap=200`: Consecutive chunks will share 200 characters to maintain context across chunk boundaries, which is crucial for many NLP tasks.
            *   `length_function=len`: Specifies that chunk size is measured by character count.
        *   Calls `splitter.split_text(text)` to perform the actual splitting.
        *   Returns a list of these smaller text chunks.

4.  **`create_manifest(file_path)` Function:**
    *   **Purpose:** Orchestrates the PDF reading and text processing, then creates a `Manifest` object.
    *   **Details:**
        *   Takes the `file_path` of the input PDF.
        *   First, it calls `readpdf(file_path)` to get the full text content of the PDF.
        *   Next, it passes this text to `process_text(text)` to obtain a list of text chunks.
        *   It then constructs a `Manifest` object:
            *   `file_name` is extracted from the `file_path` using `os.path.basename()`.
            *   `chunks_len` is set to the number of chunks returned by `process_text`.
        *   Returns the newly created `Manifest` object.

5.  **`save_manifest(manifest, output_path)` Function:**
    *   **Purpose:** Saves the `Manifest` object to a specified file in JSON format.
    *   **Details:**
        *   Takes a `manifest` object (an instance of the `Manifest` class) and an `output_path` for the JSON file.
        *   Uses `manifest.json()` (a Pydantic method) to serialize the `Manifest` object into a JSON formatted string.
        *   Opens the `output_path` in write mode (`'w'`) and writes the JSON string to the file.

6.  **Main Execution Block (`if __name__ == "__main__":`)**
    *   **Purpose:** Defines the entry point for the script and demonstrates its usage.
    *   **Details:**
        *   Sets `input_pdf` to `"sample.pdf"` (this should be replaced with the actual path to your PDF).
        *   Sets `output_manifest` to `"manifest.json"`.
        *   Calls `create_manifest(input_pdf)` to generate the manifest object.
        *   Calls `save_manifest(manifest, output_manifest)` to write the manifest to the specified JSON file.

## Installation Instructions

To set up and run this project locally, follow these steps:

1.  **Prerequisites:**
    *   Ensure you have Python 3.x installed on your system. You can download it from [python.org](https://www.python.org/downloads/).

2.  **Save the Code:**
    *   Save the provided Python code into a file named `pdf_processor.py` (or any other `.py` extension).

3.  **Install Dependencies:**
    *   Open your terminal or command prompt.
    *   Navigate to the directory where you saved `pdf_processor.py`.
    *   Install the required Python libraries using pip:
        ```bash
        pip install PyPDF2 langchain-text-splitters pydantic
        ```

4.  **Prepare Your PDF File:**
    *   Place the PDF document you wish to process in the same directory as `pdf_processor.py`.
    *   **Important:** Update the `input_pdf` variable in the `if __name__ == "__main__":` block of the script to match the exact filename of your PDF. For example, if your PDF is named `my_document.pdf`, change `input_pdf = "sample.pdf"` to `input_pdf = "my_document.pdf"`.

5.  **Run the Script:**
    *   From your terminal in the project directory, execute the script:
        ```bash
        python pdf_processor.py
        ```

6.  **Verify Output:**
    *   After running, a new file named `manifest.json` (or whatever you set `output_manifest` to) should be created in the same directory. This file will contain the filename of your processed PDF and the count of text chunks generated.

    *   Example `manifest.json` content:
        ```json
        {"file_name": "my_document.pdf", "chunks_len": 15}
        ```