from typing import Literal, Optional
from openai import AsyncOpenAI
from ..config import settings

class LLMClient:
    """Simple wrapper so we can swap providers easily."""

    def __init__(self):
        if not settings.openai_api_key:
            # Fallback to mock if no key provided
            self.mock_mode = True
            self.client = None
        else:
            self.mock_mode = False
            self.client = AsyncOpenAI(api_key=settings.openai_api_key)

    async def generate(self, prompt: str, model: str = "gpt-4o-mini") -> str:
        if self.mock_mode or not self.client:
            # Deterministic mock text for the assessment
            return f"[MOCKED RESPONSE]\n\n{prompt[:200]}...\n\n(Truncated for brevity)"
        
        try:
            response = await self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are an expert SEO article writer and strategist."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
            )
            content = response.choices[0].message.content
            return content if content else ""
        except Exception as e:
            # In a real app, you might want to log this error
            return f"Error generating content: {str(e)}"
