import anthropic
import json
from config import ANTHROPIC_API_KEY, YOUR_BACKGROUND, LEADS_PER_RUN

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)


def find_leads_from_search():
    print("Sourcing leads...")

    prompt = "Generate " + str(LEADS_PER_RUN) + " realistic pre-seed or seed stage startup founders who need growth marketing help. Industries: B2B SaaS, consumer apps, marketplaces, fintech, creator tools."
    prompt += '\n\nReturn ONLY a JSON array like this: [{"name": "First Last", "company": "Company Name", "role": "Founder & CEO", "stage": "pre-seed", "industry": "B2B SaaS", "hook": "One reason they need growth help", "context": "2-3 sentences about them"}]'

    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=2000,
        system="You generate realistic startup founder profiles. Return ONLY valid JSON, no markdown.",
        messages=[{"role": "user", "content": prompt}]
    )

    raw = response.content[0].text.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    raw = raw.strip()

    leads = json.loads(raw)
    print("Found " + str(len(leads)) + " leads")
    return leads


def score_and_filter(leads):
    print("Scoring leads for fit...")

    leads_text = json.dumps(leads, indent=2)
    prompt = "Score these leads for a growth consultant.\n\n"
    prompt += "Consultant background:\n" + YOUR_BACKGROUND + "\n\n"
    prompt += "Leads:\n" + leads_text + "\n\n"
    prompt += "Add to each: score (1-10), score_reason (one sentence), hook (sharpest outreach angle).\n"
    prompt += "Only include leads with score >= 6. Sort by score descending.\n"
    prompt += "Return ONLY the JSON array, nothing else."

    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1500,
        system="You are a lead scoring agent. Return ONLY valid JSON. No markdown.",
        messages=[{"role": "user", "content": prompt}]
    )

    raw = response.content[0].text.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    raw = raw.strip()

    try:
        scored = json.loads(raw)
        scored.sort(key=lambda x: x.get("score", 0), reverse=True)
        print(str(len(scored)) + " leads passed scoring")
        return scored
    except Exception as e:
        print("Scoring error: " + str(e))
        return leads
