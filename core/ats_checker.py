"""
ATS Checker Module
Evaluates resume ATS compatibility and provides optimization suggestions
"""

import os
import re
from typing import Dict, List, Tuple
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence
from dotenv import load_dotenv

load_dotenv()


class ATSChecker:
    """Applicant Tracking System compatibility analyzer"""
    
    def __init__(self, api_key: str = None):
        """
        Initialize ATS Checker
        
        Args:
            api_key: Google API key (optional)
        """
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            google_api_key=self.api_key,
            temperature=0.2
        )
        
        # ATS-friendly keywords by category
        self.common_ats_keywords = {
            "action_verbs": ["achieved", "managed", "led", "developed", "created", 
                           "implemented", "improved", "increased", "reduced", "designed"],
            "sections": ["experience", "education", "skills", "summary", "projects"],
            "must_have_sections": ["experience", "education", "skills"]
        }
    
    def check_ats_compatibility(self, resume_text: str) -> Dict:
        """
        Comprehensive ATS compatibility check
        
        Args:
            resume_text: Extracted resume text
            
        Returns:
            Dictionary with ATS score and recommendations
        """
        # Run various checks
        format_score = self._check_format(resume_text)
        keyword_score = self._check_keywords(resume_text)
        structure_score = self._check_structure(resume_text)
        content_score = self._check_content_quality(resume_text)
        
        # Calculate overall score (weighted average)
        overall_score = (
            format_score * 0.25 +
            keyword_score * 0.25 +
            structure_score * 0.25 +
            content_score * 0.25
        )
        
        # Generate detailed feedback
        suggestions = self._generate_ats_suggestions(resume_text, overall_score)
        
        return {
            "overall_score": round(overall_score, 1),
            "format_score": round(format_score, 1),
            "keyword_score": round(keyword_score, 1),
            "structure_score": round(structure_score, 1),
            "content_score": round(content_score, 1),
            "suggestions": suggestions,
            "ats_friendly": overall_score >= 70
        }
    
    def _check_format(self, resume_text: str) -> float:
        """Check resume format compatibility"""
        score = 100.0
        issues = []
        
        # Check for problematic characters
        if len(re.findall(r'[^\x00-\x7F]+', resume_text)) > 10:
            score -= 15
            issues.append("Contains many special characters")
        
        # Check for excessive formatting symbols
        if resume_text.count('•') + resume_text.count('▪') + resume_text.count('→') > 50:
            score -= 10
            issues.append("Excessive bullet points or symbols")
        
        # Check text length (too short or too long)
        word_count = len(resume_text.split())
        if word_count < 200:
            score -= 20
            issues.append("Resume too short")
        elif word_count > 1500:
            score -= 10
            issues.append("Resume too lengthy")
        
        return max(score, 0)
    
    def _check_keywords(self, resume_text: str) -> float:
        """Check for important keywords and action verbs"""
        score = 70.0  # Base score
        resume_lower = resume_text.lower()
        
        # Check for action verbs
        action_verb_count = sum(1 for verb in self.common_ats_keywords["action_verbs"] 
                                if verb in resume_lower)
        score += min(action_verb_count * 2, 20)  # Up to 20 points
        
        # Check for quantifiable achievements (numbers)
        numbers = re.findall(r'\d+[%]?', resume_text)
        if len(numbers) >= 5:
            score += 10
        elif len(numbers) >= 3:
            score += 5
        
        return min(score, 100)
    
    def _check_structure(self, resume_text: str) -> float:
        """Check resume structure and organization"""
        score = 100.0
        resume_lower = resume_text.lower()
        
        # Check for must-have sections
        missing_sections = []
        for section in self.common_ats_keywords["must_have_sections"]:
            if section not in resume_lower:
                missing_sections.append(section)
                score -= 20
        
        # Check for contact information
        has_email = bool(re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', resume_text))
        has_phone = bool(re.search(r'(\+\d{1,3}[- ]?)?\(?\d{3}\)?[- ]?\d{3}[- ]?\d{4}', resume_text))
        
        if not has_email:
            score -= 15
        if not has_phone:
            score -= 10
        
        return max(score, 0)
    
    def _check_content_quality(self, resume_text: str) -> float:
        """Use LLM to assess content quality for ATS"""
        prompt = PromptTemplate(
            input_variables=["resume"],
            template="""Evaluate this resume's content quality for ATS systems. Consider:
- Clear job titles and company names
- Quantifiable achievements
- Relevant skills and keywords
- Professional language
- Chronological clarity

Resume:
{resume}

Rate the content quality from 0-100 and explain briefly (2-3 sentences).

Format your response as:
SCORE: [number]
EXPLANATION: [brief explanation]

Response:"""
        )
        
        chain = prompt | self.llm
        result = chain.invoke({"resume": resume_text[:3000]}).content  # Limit text length
        
        # Extract score
        try:
            score_match = re.search(r'SCORE:\s*(\d+)', result)
            if score_match:
                return float(score_match.group(1))
        except:
            pass
        
        return 75.0  # Default score if parsing fails
    
    def _generate_ats_suggestions(self, resume_text: str, overall_score: float) -> List[str]:
        """Generate ATS improvement suggestions"""
        prompt = PromptTemplate(
            input_variables=["resume", "score"],
            template="""This resume has an ATS compatibility score of {score}/100. 

Resume:
{resume}

Provide 5-7 specific, actionable suggestions to improve ATS compatibility. Focus on:
1. Format and structure improvements
2. Keyword optimization
3. Section organization
4. Content clarity
5. Quantifiable achievements

List each suggestion with a number.

Suggestions:"""
        )
        
        chain = prompt | self.llm
        result = chain.invoke({"resume": resume_text[:3000], "score": overall_score}).content
        
        # Parse suggestions
        suggestions = [s.strip() for s in result.strip().split('\n') 
                      if s.strip() and s.strip()[0].isdigit()]
        
        return suggestions
    
    def check_keyword_match(self, resume_text: str, job_keywords: List[str]) -> Dict:
        """
        Check how well resume matches specific job keywords
        
        Args:
            resume_text: Resume content
            job_keywords: List of keywords from job description
            
        Returns:
            Dictionary with matching analysis
        """
        resume_lower = resume_text.lower()
        
        matched_keywords = []
        missing_keywords = []
        
        for keyword in job_keywords:
            if keyword.lower() in resume_lower:
                matched_keywords.append(keyword)
            else:
                missing_keywords.append(keyword)
        
        match_percentage = (len(matched_keywords) / len(job_keywords) * 100) if job_keywords else 0
        
        return {
            "match_percentage": round(match_percentage, 1),
            "matched_keywords": matched_keywords,
            "missing_keywords": missing_keywords,
            "total_keywords": len(job_keywords),
            "matched_count": len(matched_keywords)
        }
    
    def generate_keyword_suggestions(self, resume_text: str, missing_keywords: List[str]) -> str:
        """
        Generate suggestions for incorporating missing keywords
        
        Args:
            resume_text: Resume content
            missing_keywords: Keywords not found in resume
            
        Returns:
            Suggestions text
        """
        if not missing_keywords:
            return "All key keywords are present in the resume!"
        
        prompt = PromptTemplate(
            input_variables=["resume", "keywords"],
            template="""The resume is missing these important keywords: {keywords}

Resume:
{resume}

Suggest specific ways to naturally incorporate these keywords into the resume. 
For each keyword, explain:
1. Where to add it (which section)
2. How to phrase it naturally
3. Why it's important

Suggestions:"""
        )
        
        chain = prompt | self.llm
        result = chain.invoke({
            "resume": resume_text[:2000],
            "keywords": ", ".join(missing_keywords)
        }).content
        
        return result.strip()


# Convenience functions
def check_ats_score(resume_text: str, api_key: str = None) -> Dict:
    """Quick ATS compatibility check"""
    checker = ATSChecker(api_key=api_key)
    return checker.check_ats_compatibility(resume_text)


def analyze_keyword_match(resume_text: str, job_keywords: List[str], api_key: str = None) -> Dict:
    """Analyze keyword matching with job requirements"""
    checker = ATSChecker(api_key=api_key)
    return checker.check_keyword_match(resume_text, job_keywords)
