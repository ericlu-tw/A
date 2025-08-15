# arXiv Paper Summarizer

This project is a Python script that allows you to search for papers on arXiv by a keyword and a specific publication date, and it will provide a summary for each of the top 5 papers found.

## Setup

1.  **Clone the repository or download the files.**

2.  **Navigate to the project directory:**
    ```bash
    cd arxiv_summarizer
    ```

3.  **Create a virtual environment and install the required packages.**
    This project requires Python 3. Due to the specifics of the dependencies, it is recommended to install them using the following command which specifies the PyTorch CPU index.

    ```bash
    python3 -m venv venv && \
    source venv/bin/activate && \
    pip install arxiv transformers accelerate torch --extra-index-url https://download.pytorch.org/whl/cpu
    ```
    *Note: The first time you run this, it will download the necessary machine learning models, which may take some time and a significant amount of disk space.*

## Usage

To use the script, you need to provide a search query and a date in `YYYY-MM-DD` format as command-line arguments.

**Activate the virtual environment first:**
```bash
source venv/bin/activate
```

**Run the script:**
```bash
python arxiv_summarizer.py "your search query" "YYYY-MM-DD"
```

**Example:**
```bash
python arxiv_summarizer.py "quantum entanglement" "2023-11-20"
```

The script will then print the titles, authors, publication dates, and summaries of the papers it finds.
