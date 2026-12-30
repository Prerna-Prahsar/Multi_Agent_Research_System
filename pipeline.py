
import re
from rich import print

from agents import (
    build_reader_agent,
    build_search_agent,
    writer_chain,
    critic_chain
)


def run_research_pipeline(topic: str) -> dict:

    state = {}

    # Step 1 - Search Agent
    print("\n" + " =" * 50)
    print("Step 1 - Search agent is working...")
    print("=" * 50)

    search_agent = build_search_agent()

    search_result = search_agent.invoke({
        "messages": [
            ("user", f"Find recent, reliable and detailed information about: {topic}")
        ]
    })

    state["search_results"] = search_result["messages"][-1].content

    print("\nSearch Results:\n", state["search_results"])


    # Step 2 - Reader Agent
    print("\n" + " =" * 50)
    print("Step 2 - Reader agent is scraping top resources...")
    print("=" * 50)

    # Extract URLs from search results
    urls = re.findall(
        r'https?://[^\s)\]>]+',
        state["search_results"]
    )

    # Remove duplicate URLs and keep only first 5
    urls = list(dict.fromkeys(urls))[:5]

    if not urls:
        raise ValueError("No URLs found in search results.")

    print("\nURLs selected for scraping:")
    for url in urls:
        print(url)

    # Send only selected URLs to Reader Agent
    reader_input = "\n".join(urls)

    reader_agent = build_reader_agent()

    reader_result = reader_agent.invoke({
        "messages": [
            (
                "user",
                f"Research the topic: {topic}\n\n"
                f"Scrape the following URLs and extract detailed, "
                f"relevant information. Include the source URL "
                f"for each extracted section.\n\n"
                f"URLs:\n{reader_input}"
            )
        ]
    })

    state["scraped_content"] = reader_result["messages"][-1].content

    print("\nScraped Content:\n", state["scraped_content"])


    # Step 3 - Writer Chain
    print("\n" + " =" * 50)
    print("Step 3 - Writer is drafting the report...")
    print("=" * 50)

    research_combined = (
        f"SEARCH RESULTS:\n{state['search_results'][:3000]}\n\n"
        f"DETAILED SCRAPED CONTENT:\n{state['scraped_content'][:6000]}"
    )

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print("\nFinal Report:\n", state["report"])


    # Step 4 - Critic Chain
    print("\n" + " =" * 50)
    print("Step 4 - Critic is reviewing the report...")
    print("=" * 50)

    state["feedback"] = critic_chain.invoke({
        "report": state["report"]
    })

    print("\nCritic Report:\n", state["feedback"])

    return state


if __name__ == "__main__":

    topic = input("\nEnter a research topic: ")

    try:
        result = run_research_pipeline(topic)
        print("\n[bold green]Research pipeline completed successfully![/bold green]")

    except Exception as e:
        print(f"\n[bold red]Pipeline failed:[/bold red] {e}")
