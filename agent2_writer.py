import anthropic
import json
from config import ANTHROPIC_API_KEY, YOUR_NAME, YOUR_BACKGROUND

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

def research_lead(lead):
    print(f"  🔬 Researching {lead['name']} at {lead['company']}...")

    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=600,
        system="You are a sharp business research agent. Be specific and actionable, never generic.",
        messages=[{
            "role": "user",
            "content": f"""Build a quick research brief for a growth consultant doing cold outreach.

Target:
- Name: {lead['name']}
- Company: {lead['company']}
- Role: {lead['role']}
- Stage: {lead['stage']}
- Industry: {lead['industry']}
- Hook: {lead['hook']}
- Context: {lead['context']}

Write 3 bullet points:
1. What the company does and their biggest growth challenge right now
2. One specific, interesting thing about what they're building worth mentioning in an opener
3. One thing NOT to say when reaching out to this type of founder

Be specific. 1-2 sentences each."""
        }]
    )

    return response.content[0].text.strip()


def write_email(lead, research):
    print(f"  ✍️  Writing email for {lead['name']}...")

    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=300,
        system="You write casual, warm, human LinkedIn notes. You copy the sender's voice exactly and never deviate from the format given.",
        messages=[{
            "role": "user",
            "content": f"""Write a LinkedIn note from {YOUR_NAME} to {lead['name']} at {lead['company']}.

Research:
{research}

Copy this format EXACTLY — same structure, same length, same casual tone. Only change the [brackets]:

"Hey [first name]! [One sentence about something specific and genuine you noticed about their company or what they're building — keep it short and real, not salesy]. In college I built two ventures from zero - Cerca, a dating app that raised $2.6M and hit 300K downloads where I built the growth engine that drove 100M organic views, plus an events company that did $200K in revenue. Doing contracted work with a few startups - think I'd be a good fit!"

Rules:
- Do NOT change anything after the first sentence — the rest must stay word for word
- The opening sentence should feel like something a real person noticed, not a compliment
- Never mention AI, automation, or tech consulting — this is growth marketing only
- Return only the message, nothing else"""
        }]
    )

    body = response.content[0].text.strip()
    subject = f"Quick question — {lead['company']}"
    return subject, body


def process_leads(leads):
    print("✍️  Agent 2: Writing emails...\n")
    results = []

    for lead in leads:
        research = research_lead(lead)
        subject, body = write_email(lead, research)

        results.append({
            **lead,
            "research": research,
            "email_subject": subject,
            "email_body": body,
            "status": "pending"
        })

        print(f"  ✅ Done — {lead['name']}\n")

    return results
