"""
Company scoring module using LLM with web search.
"""
from typing import List, Optional
from openai import OpenAI
from models import CompanyData, ScoredCompany
import config


class CompanyScorer:
    """Scores companies against investment criteria using LLM."""
    
    def __init__(self):
        self.client = OpenAI(api_key=config.OPENAI_API_KEY)
        self.model = config.LLM_SCORING_MODEL
    
    async def score_companies(
        self,
        companies: List[CompanyData],
        criteria: str,
        max_companies: Optional[int] = None
    ) -> List[ScoredCompany]:
        """
        Score companies against investment criteria.
        
        Args:
            companies: List of companies to score
            criteria: Natural language investment criteria
            max_companies: Maximum number of companies to score
        
        Returns:
            List of ScoredCompany objects with scores and reasoning
        """
        if max_companies:
            companies = companies[:max_companies]
        
        scored_companies = []
        
        for i, company in enumerate(companies, 1):
            print(f"Scoring company {i}/{len(companies)}: {company.name}")
            
            try:
                score, reasoning = await self._score_single_company(company, criteria)
                
                scored_company = ScoredCompany(
                    company_data=company,
                    score=score,
                    reasoning=reasoning
                )
                
                scored_companies.append(scored_company)
                print(f"  Score: {score}/10")
                
            except Exception as e:
                print(f"  ✗ Error scoring {company.name}: {str(e)}")
        
        return scored_companies
    
    async def _score_single_company(
        self,
        company: CompanyData,
        criteria: str
    ) -> tuple[float, str]:
        """Score a single company."""
        
        prompt = f"""Score this company against the investment criteria on a scale of 0-10.

COMPANY:
Name: {company.name}
URL: {company.url}
Description: {company.description}
Industry: {company.industry}
Location: {company.location}

INVESTMENT CRITERIA:
{criteria}

Provide:
1. A score from 0-10 (10 = perfect match)
2. Brief reasoning for the score

Format your response as:
SCORE: X.X
REASONING: Your explanation here
"""
        
        # TODO: Implement actual OpenAI API call with web search
        # For now, return placeholder
        return 5.0, "Scoring not yet fully implemented"
