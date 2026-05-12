from app.services.retriever import retrieve


def build_query(context):
    query = ""

    if context["role"]:
        query += context["role"] + " "

    if context["needs_personality"]:
        query += "personality communication stakeholder "

    if context["needs_cognitive"]:
        query += "cognitive aptitude reasoning "

    return query


def recommend(context):
    query = build_query(context)

    results = retrieve(query, top_k=5)

    recommendations = []

    for r in results:
        recommendations.append(
            {
                "name": r.get("name", ""),
                "url": r.get("url", ""),
                "test_type": r.get("test_type", ""),
            }
        )

    return recommendations