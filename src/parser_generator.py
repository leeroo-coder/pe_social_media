"""
LLM-based parser generation with retry logic and validation.
"""
from typing import List, Tuple, Optional
from anthropic import Anthropic
from models import CompanyData, PageSnapshot, ParserResult
import config
import json


class ParserGenerator:
    """Generates JavaScript extraction code using LLM."""
    
    def __init__(self):
        self.client = Anthropic(api_key=config.ANTHROPIC_API_KEY)
        self.model = config.LLM_MODEL
    
    async def generate_and_validate(
        self,
        page,
        snapshot: PageSnapshot,
        schema: dict,
        max_retries: int = None
    ) -> Tuple[str, List[CompanyData]]:
        """
        Generate parser and validate results with retry logic.
        
        Args:
            page: Playwright page object
            snapshot: Page snapshot for LLM context
            schema: Target schema for extraction
            max_retries: Maximum retry attempts
        
        Returns:
            Tuple of (extraction_code, validated_results)
        """
        if max_retries is None:
            max_retries = config.MAX_PARSER_RETRIES
        
        error_feedback = None
        
        for attempt in range(max_retries):
            print(f"   Parser generation attempt {attempt + 1}/{max_retries}")
            
            extraction_code = await self._generate_parser(
                snapshot=snapshot,
                schema=schema,
                error_feedback=error_feedback
            )
            
            try:
                results = await page.evaluate(extraction_code)
                
                if not results or len(results) == 0:
                    error_feedback = "Parser returned empty array. Ensure extraction logic finds all company elements."
                    continue
                
                validated_results = [CompanyData(**item) for item in results]
                print(f"   ✓ Parser generated successfully, extracted {len(validated_results)} companies")
                return extraction_code, validated_results
                
            except Exception as e:
                error_feedback = f"Parser execution error: {str(e)}"
                print(f"   ✗ Parser failed: {error_feedback}")
        
        raise Exception(f"Failed to generate valid parser after {max_retries} attempts")
    
    async def _generate_parser(
        self,
        snapshot: PageSnapshot,
        schema: dict,
        error_feedback: Optional[str] = None
    ) -> str:
        """Generate JavaScript extraction code using LLM."""
        
        prompt = self._build_prompt(snapshot, schema, error_feedback)
        
        response = self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            messages=[{"role": "user", "content": prompt}]
        )
        
        extraction_code = self._extract_code(response.content[0].text)
        return extraction_code
    
    def _build_prompt(
        self,
        snapshot: PageSnapshot,
        schema: dict,
        error_feedback: Optional[str] = None
    ) -> str:
        """Build prompt for LLM parser generation."""
        
        prompt = f"""You are a web scraping expert. Generate JavaScript code to extract company data from this page.

TARGET SCHEMA:
{json.dumps(schema, indent=2)}

PAGE INFORMATION:
URL: {snapshot.url}
Element Counts: {snapshot.element_counts}

HTML DIGEST (truncated):
{snapshot.html_digest[:config.HTML_TRUNCATE_CHARS]}

REQUIREMENTS:
1. Return a JavaScript function that extracts an array of company objects
2. Each object must match the target schema
3. Use DOM methods (querySelector, querySelectorAll, etc.)
4. Handle missing fields gracefully (return null/undefined)
5. Return the function wrapped in: (function() {{ ... return results; }})()

"""
        
        if error_feedback:
            prompt += f"\nPREVIOUS ERROR:\n{error_feedback}\n\nPlease fix the issue and regenerate the parser.\n"
        
        prompt += "\nGenerate ONLY the JavaScript code, no explanations."
        
        return prompt
    
    def _extract_code(self, response_text: str) -> str:
        """Extract JavaScript code from LLM response."""
        if "```javascript" in response_text:
            code = response_text.split("```javascript")[1].split("```")[0].strip()
        elif "```" in response_text:
            code = response_text.split("```")[1].split("```")[0].strip()
        else:
            code = response_text.strip()
        
        return code
