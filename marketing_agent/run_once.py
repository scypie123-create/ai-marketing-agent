from __future__ import annotations

import json
from datetime import date
from typing import Any

from openai import OpenAI

from prompts import build_ideas_prompt, build_research_prompt


class MarketingIdeasAgent:
    def __init__(self, api_key: str, model: str) -> None:
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def run(self, config: dict, run_date: date | None = None) -> dict[str, Any]:
        current_date = run_date or date.today()
        research_notes = self._research(config, current_date)
        ideas = self._generate_ideas(config, research_notes, current_date)
        ideas["research_notes"] = research_notes
        return ideas

    def _research(self, config: dict, run_date: date) -> str:
        response = self.client.responses.create(
            model=self.model,
            tools=[{"type": "web_search"}],
            input=build_research_prompt(config, run_date),
        )
        return response.output_text

    def _generate_ideas(self, config: dict, research_notes: str, run_date: date) -> dict[str, Any]:
        response = self.client.responses.create(
            model=self.model,
            input=build_ideas_prompt(config, research_notes, run_date),
            text={
                "format": {
                    "type": "json_schema",
                    "name": "daily_campaign_ideas",
                    "schema": self._schema(),
                    "strict": True,
                }
            },
        )
        return json.loads(response.output_text)

    @staticmethod
    def _schema() -> dict[str, Any]:
        idea_schema = {
            "type": "object",
            "additionalProperties": False,
            "properties": {
                "rank": {"type": "integer"},
                "title": {"type": "string"},
                "core_angle": {"type": "string"},
                "target_audience": {"type": "string"},
                "channel": {"type": "string"},
                "campaign_format": {"type": "string"},
                "why_now": {"type": "string"},
                "competitor_edge": {"type": "string"},
                "execution_steps": {
                    "type": "array",
                    "items": {"type": "string"},
                    "minItems": 3,
                    "maxItems": 6,
                },
                "sample_copy": {"type": "string"},
                "primary_kpi": {"type": "string"},
                "impact_score": {"type": "integer", "minimum": 1, "maximum": 5},
                "effort_score": {"type": "integer", "minimum": 1, "maximum": 5},
            },
            "required": [
                "rank",
                "title",
                "core_angle",
                "target_audience",
                "channel",
                "campaign_format",
                "why_now",
                "competitor_edge",
                "execution_steps",
                "sample_copy",
                "primary_kpi",
                "impact_score",
                "effort_score",
            ],
        }

        return {
            "type": "object",
            "additionalProperties": False,
            "properties": {
                "company": {"type": "string"},
                "date": {"type": "string"},
                "executive_summary": {"type": "string"},
                "competitor_insights": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "additionalProperties": False,
                        "properties": {
                            "competitor": {"type": "string"},
                            "observed_campaign_or_theme": {"type": "string"},
                            "opportunity_for_100_hires": {"type": "string"},
                        },
                        "required": [
                            "competitor",
                            "observed_campaign_or_theme",
                            "opportunity_for_100_hires",
                        ],
                    },
                },
                "ideas": {
                    "type": "array",
                    "items": idea_schema,
                    "minItems": 20,
                    "maxItems": 20,
                },
            },
            "required": [
                "company",
                "date",
                "executive_summary",
                "competitor_insights",
                "ideas",
            ],
        }
ideas = [
    "Launch LinkedIn founder-led content campaign",
    "Create AI-generated cold email funnel",
    "Run competitor comparison ads",
    "Start weekly marketing insights newsletter",
]

print("\nMarketing Campaign Ideas:\n")

for i, idea in enumerate(ideas, 1):
    print(f"{i}. {idea}")
    ideas = [
    "LinkedIn founder content strategy",
    "AI cold email outreach campaign",
    "Competitor comparison ad funnel",
    "Weekly startup insights newsletter"
]

with open("report.txt", "w") as file:
    for idea in ideas:
        file.write("- " + idea + "\n")

print("Report generated successfully!")
ideas = [
    "LinkedIn founder content strategy",
    "AI cold email outreach campaign",
    "Competitor comparison ad funnel",
    "Weekly startup insights newsletter"
]

with open("report.txt", "w") as file:
    for idea in ideas:
        file.write("- " + idea + "\n")

print("Report generated successfully!")
ideas = [
    "LinkedIn founder content strategy",
    "AI cold email outreach campaign",
    "Competitor comparison ad funnel",
    "Weekly startup insights newsletter"
]

file = open("report.txt", "w")

for idea in ideas:
    file.write("- " + idea + "\n")

file.close()

print("Report generated successfully!")