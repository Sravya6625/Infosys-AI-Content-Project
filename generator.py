import random

def generate_content(topic, tone, audience, objective,
                     industry, content_type,
                     format_type, cta,
                     include_hashtags, required_words):

    # ----------------------------
    # Clean sentence bank
    # ----------------------------
    sentence_bank = [
        f"{topic} plays an important role for {audience}.",
        f"In the {industry} field, {topic} is highly valuable.",
        f"Understanding {topic} helps improve decision making and confidence.",
        f"It is widely used across the {industry} industry today.",
        f"Experts believe mastering {topic} leads to better opportunities.",
        f"Consistent learning and practice improve long-term success.",
        f"It helps individuals grow both personally and professionally.",
        f"Many professionals rely on {topic} in their daily work.",
        f"Applying {topic} in real life improves outcomes significantly.",
        f"{topic} continues to evolve in modern times."
    ]

    # ----------------------------
    # Start content
    # ----------------------------
    used = set()
    words = []

    intro = f"{topic} is an important topic for {audience}."
    words.extend(intro.split())

    # ----------------------------
    # Build content without repetition
    # ----------------------------
    while len(words) < required_words:
        available_sentences = [s for s in sentence_bank if s not in used]

        # reset if all used
        if not available_sentences:
            used.clear()
            available_sentences = sentence_bank

        sentence = random.choice(available_sentences)
        used.add(sentence)

        words.extend(sentence.split())

    # ----------------------------
    # Exact word control (safe cut)
    # ----------------------------
    words = words[:required_words]

    # Fix ending punctuation
    if words and not words[-1].endswith("."):
        words[-1] = words[-1] + "."

    final_text = " ".join(words)

    # ----------------------------
    # Content type enhancements
    # ----------------------------
    if content_type.lower() == "advertisement":
        final_text += "\n\nTake action today and improve your results instantly."

    elif content_type.lower() == "email":
        final_text = (
            "Subject: Important Update\n\n"
            "Dear Reader,\n\n" +
            final_text +
            "\n\nBest Regards,\nTeam"
        )

    elif content_type.lower() == "blog":
        final_text = (
            "INTRO:\n" +
            final_text +
            "\n\nCONCLUSION:\nThis topic is very important for long-term growth."
        )

    # ----------------------------
    # Hashtags
    # ----------------------------
    if include_hashtags:
        final_text += "\n\n#AI #Growth #Success #Learning #Development"

    return final_text