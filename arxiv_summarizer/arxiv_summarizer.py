import arxiv
import argparse
from transformers import pipeline
from datetime import datetime, timedelta

def summarize_text(text, summarizer):
    """Summarizes a given text using the summarization pipeline."""
    try:
        # Truncate text to avoid issues with very long abstracts
        max_length = 1024
        if len(text) > max_length:
            text = text[:max_length]

        summary = summarizer(text, max_length=100, min_length=30, do_sample=False)
        return summary[0]['summary_text']
    except Exception as e:
        return f"Error during summarization: {e}"

def search_and_summarize(query, date_str, max_results=5):
    """Searches arXiv for papers and summarizes them."""

    # Initialize the summarization pipeline
    # Using a specific model known for summarization
    print("Initializing summarization model... (This may take a moment)")
    try:
        summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")
        print("Model initialized successfully.")
    except Exception as e:
        print(f"Failed to initialize the model: {e}")
        return

    # The arxiv API query format is "au:name AND ti:title" etc.
    # For keywords, we can just pass the query string.
    # The date filtering is not directly supported in a simple query string for specific dates.
    # The library fetches recent papers, so we'll have to filter by date ourselves.

    print(f"Searching for papers with query: '{query}'")

    # Using the recommended Client interface
    client = arxiv.Client()
    search = arxiv.Search(
      query = query,
      max_results = 100, # Fetch more results to filter by date
      sort_by = arxiv.SortCriterion.Relevance
    )

    try:
        target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        print("Error: Date must be in YYYY-MM-DD format.")
        return

    found_papers = []

    print(f"Filtering results for date: {target_date.strftime('%Y-%m-%d')}")

    for result in client.results(search):
        # The published date is a datetime object
        if result.published.date() == target_date:
            found_papers.append(result)
        if len(found_papers) >= max_results:
            break

    if not found_papers:
        print("No papers found for the specified query and date.")
        return

    print(f"\nFound {len(found_papers)} papers. Summarizing...\n")

    for i, paper in enumerate(found_papers):
        print(f"--- Paper {i+1}/{len(found_papers)} ---")
        print(f"Title: {paper.title}")
        print(f"Authors: {', '.join(author.name for author in paper.authors)}")
        print(f"Published: {paper.published.date()}")

        summary = summarize_text(paper.summary, summarizer)
        print(f"Summary: {summary}")
        print("-" * (len(f"--- Paper {i+1}/{len(found_papers)} ---")))
        print()


def main():
    """Main function to parse arguments and run the search."""
    parser = argparse.ArgumentParser(description="Search arXiv and summarize papers.")
    parser.add_argument("query", type=str, help="The search query (e.g., 'quantum computing').")
    parser.add_argument("date", type=str, help="The date to search for papers in YYYY-MM-DD format.")

    args = parser.parse_args()

    search_and_summarize(args.query, args.date)

if __name__ == "__main__":
    main()
