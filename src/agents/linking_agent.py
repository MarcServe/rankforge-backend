from ..models.linking import LinkingPlan, InternalLinkSuggestion, ExternalReference

class LinkingAgent:
    def generate(self, topic: str) -> LinkingPlan:
        # In a real system you’d use internal site map / knowledge of content.
        internal = [
            InternalLinkSuggestion(
                anchor_text="SEO keyword research tools",
                suggested_target_slug="seo-keyword-research-tools",
            ),
            InternalLinkSuggestion(
                anchor_text="content optimization checklist",
                suggested_target_slug="content-optimization-checklist",
            ),
            InternalLinkSuggestion(
                anchor_text="how to build a remote team toolkit",
                suggested_target_slug="remote-team-toolkit",
            ),
        ]

        external = [
            ExternalReference(
                anchor_text="State of Remote Work report",
                url="https://buffer.com/state-of-remote-work",
                context_hint="Cite in the section about why productivity tools matter.",
            ),
            ExternalReference(
                anchor_text="Harvard Business Review on remote collaboration",
                url="https://hbr.org/",
                context_hint="Cite when discussing collaboration best practices.",
            ),
        ]

        return LinkingPlan(internal_links=internal, external_references=external)

