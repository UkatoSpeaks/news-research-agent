from src.llm.groq_client import llm


def summarize_node(state):

    articles_text = "\n\n".join([
        f"""
        Title: {article.get("title", "")}

        Content:
        {article.get("content", "")}
        """
        for article in state["search_results"]
    ])

    prompt = f"""
    You are an expert research analyst.

    Analyze the following articles and provide:

    1. Key insights
    2. Important developments
    3. Emerging trends
    4. A concise conclusion

    Articles:

    {articles_text}
    """

    response = llm.invoke(prompt)

    return {
        "summary": response.content
    }