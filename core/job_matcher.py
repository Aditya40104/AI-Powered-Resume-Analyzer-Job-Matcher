"""
Job Matcher Module
Matches resumes to job descriptions and calculates alignment scores
"""

import os
import re
from typing import Dict, List, Tuple
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence
from dotenv import load_dotenv

load_dotenv()


class JobMatcher:
    """Intelligent job-resume matching system"""
    
    def __init__(self, api_key: str = None):
        """
        Initialize Job Matcher
        
        Args:
            api_key: Google API key (optional)
        """
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            google_api_key=self.api_key,
            temperature=0.3
        )
    
    def match_resume_to_job(self, resume_text: str, job_description: str) -> Dict:
        """
        Comprehensive job-resume matching analysis
        
        Args:
            resume_text: Extracted resume text
            job_description: Job posting description
            
        Returns:
            Dictionary with matching results and recommendations
        """
        # Calculate alignment score
        alignment_score = self._calculate_alignment_score(resume_text, job_description)
        
        # Identify skill gaps
        skill_gaps = self._identify_skill_gaps(resume_text, job_description)
        
        # Extract matching strengths
        matching_strengths = self._find_matching_strengths(resume_text, job_description)
        
        # Generate recommendations
        recommendations = self._generate_job_specific_recommendations(
            resume_text, job_description, skill_gaps
        )
        
        # Determine fit level
        fit_level = self._determine_fit_level(alignment_score)
        
        return {
            "alignment_score": alignment_score,
            "fit_level": fit_level,
            "matching_strengths": matching_strengths,
            "skill_gaps": skill_gaps,
            "recommendations": recommendations,
            "is_good_match": alignment_score >= 70
        }
    
    def _calculate_alignment_score(self, resume_text: str, job_description: str) -> float:
        """Calculate overall alignment score between resume and job"""
        prompt = PromptTemplate(
            input_variables=["resume", "job"],
            template="""Analyze how well this resume matches the job description. Consider:
- Required skills and experience match
- Qualifications alignment
- Role responsibilities match
- Industry/domain fit
- Years of experience match

Resume:
{resume}

Job Description:
{job}

Provide an alignment score from 0-100 where:
- 90-100: Excellent match, highly qualified
- 75-89: Good match, well qualified
- 60-74: Moderate match, somewhat qualified
- 40-59: Weak match, underqualified
- 0-39: Poor match, not suitable

Format your response as:
SCORE: [number]
REASONING: [2-3 sentences explaining the score]

Response:"""
        )
        
        chain = prompt | self.llm
        result = chain.invoke({"resume": resume_text[:2500], "job": job_description[:2000]}).content
        
        # Extract score
        try:
            score_match = re.search(r'SCORE:\s*(\d+)', result)
            if score_match:
                return float(score_match.group(1))
        except:
            pass
        
        return 50.0  # Default moderate score
    
    def _identify_skill_gaps(self, resume_text: str, job_description: str) -> List[str]:
        """Identify missing skills and qualifications"""
        prompt = PromptTemplate(
            input_variables=["resume", "job"],
            template="""Compare the resume to the job requirements and identify skill gaps.

Job Description:
{job}

Resume:
{resume}

List the key skills, qualifications, or experiences mentioned in the job description that are:
1. Missing from the resume
2. Underrepresented in the resume

Focus on the most important gaps that would impact candidacy.
List each gap as a numbered item.

Skill Gaps:"""
        )
        
        chain = prompt | self.llm
        result = chain.invoke({"resume": resume_text[:2500], "job": job_description[:2000]}).content
        
        # Parse gaps
        gaps = [g.strip() for g in result.strip().split('\n') 
                if g.strip() and (g.strip()[0].isdigit() or g.strip().startswith('-'))]
        
        return gaps
    
    def _find_matching_strengths(self, resume_text: str, job_description: str) -> List[str]:
        """Identify areas where resume strongly matches job requirements"""
        prompt = PromptTemplate(
            input_variables=["resume", "job"],
            template="""Identify the key strengths and qualifications from the resume that align well with this job description.

Job Description:
{job}

Resume:
{resume}

List 4-6 specific strengths where the resume demonstrates:
- Direct relevant experience
- Required technical skills
- Matching qualifications
- Relevant achievements

Format as numbered list.

Matching Strengths:"""
        )
        
        chain = prompt | self.llm
        result = chain.invoke({"resume": resume_text[:2500], "job": job_description[:2000]}).content
        
        # Parse strengths
        strengths = [s.strip() for s in result.strip().split('\n') 
                    if s.strip() and s.strip()[0].isdigit()]
        
        return strengths
    
    def _generate_job_specific_recommendations(
        self, resume_text: str, job_description: str, skill_gaps: List[str]
    ) -> List[str]:
        """Generate recommendations to improve job match"""
        prompt = PromptTemplate(
            input_variables=["resume", "job", "gaps"],
            template="""Based on this job description and identified skill gaps, provide specific recommendations to improve the resume for this position.

Job Description:
{job}

Current Skill Gaps:
{gaps}

Resume:
{resume}

Provide 5-7 actionable recommendations focusing on:
1. How to highlight relevant experience for this role
2. Keywords to add from the job description
3. Skills to emphasize or reframe
4. Achievements to highlight
5. Resume sections to modify

Number each recommendation.

Recommendations:"""
        )
        
        chain = prompt | self.llm
        gaps_text = '\n'.join(skill_gaps) if skill_gaps else "None identified"
        result = chain.invoke({
            "resume": resume_text[:2000],
            "job": job_description[:1500],
            "gaps": gaps_text[:500]
        }).content
        
        # Parse recommendations
        recommendations = [r.strip() for r in result.strip().split('\n') 
                         if r.strip() and r.strip()[0].isdigit()]
        
        return recommendations
    
    def _determine_fit_level(self, score: float) -> str:
        """Determine fit level based on alignment score"""
        if score >= 90:
            return "Excellent Fit"
        elif score >= 75:
            return "Good Fit"
        elif score >= 60:
            return "Moderate Fit"
        elif score >= 40:
            return "Weak Fit"
        else:
            return "Poor Fit"
    
    def extract_job_requirements(self, job_description: str) -> Dict:
        """
        Extract structured requirements from job description
        
        Args:
            job_description: Job posting text
            
        Returns:
            Dictionary with extracted requirements
        """
        prompt = PromptTemplate(
            input_variables=["job"],
            template="""Extract and categorize the key requirements from this job description.

Job Description:
{job}

Extract and list:
1. Required Skills (technical and soft skills):
2. Required Experience (years and type):
3. Required Education:
4. Preferred Qualifications:
5. Key Responsibilities:

Format each section as a bulleted list.

Extracted Requirements:"""
        )
        
        chain = prompt | self.llm
        result = chain.invoke({"job": job_description}).content
        
        return {"extracted_requirements": result.strip()}
    
    def suggest_job_roles(self, resume_text: str, num_suggestions: int = 5) -> List[Dict]:
        """
        Suggest suitable job roles based on resume
        
        Args:
            resume_text: Resume content
            num_suggestions: Number of role suggestions to generate
            
        Returns:
            List of suggested roles with reasoning
        """
        prompt = PromptTemplate(
            input_variables=["resume", "num"],
            template="""Based on this resume, suggest {num} suitable job roles/positions the candidate should consider.

Resume:
{resume}

For each suggested role, provide:
- Role Title
- Why it's a good fit (2-3 sentences)
- Key qualifications they already have

Format each suggestion clearly with numbering.

Suggested Roles:"""
        )
        
        chain = prompt | self.llm
        result = chain.invoke({"resume": resume_text[:3000], "num": num_suggestions}).content
        
        # Parse suggestions (simplified - return as text)
        suggestions_text = result.strip()
        
        return [{"suggestions": suggestions_text}]
    
    def compare_multiple_candidates(
        self, resumes: List[Tuple[str, str]], job_description: str
    ) -> List[Dict]:
        """
        Compare multiple candidates for a position
        
        Args:
            resumes: List of (candidate_name, resume_text) tuples
            job_description: Job description to match against
            
        Returns:
            List of comparison results sorted by match score
        """
        results = []
        
        for name, resume_text in resumes:
            match_result = self.match_resume_to_job(resume_text, job_description)
            results.append({
                "candidate_name": name,
                "alignment_score": match_result["alignment_score"],
                "fit_level": match_result["fit_level"],
                "key_strengths": match_result["matching_strengths"][:3],
                "top_gaps": match_result["skill_gaps"][:3]
            })
        
        # Sort by alignment score (descending)
        results.sort(key=lambda x: x["alignment_score"], reverse=True)
        
        return results


# Convenience functions
def match_resume_to_job_quick(
    resume_text: str, job_description: str, api_key: str = None
) -> Dict:
    """Quick job matching"""
    matcher = JobMatcher(api_key=api_key)
    return matcher.match_resume_to_job(resume_text, job_description)


def get_job_suggestions(resume_text: str, api_key: str = None) -> List[Dict]:
    """Get job role suggestions based on resume"""
    matcher = JobMatcher(api_key=api_key)
    return matcher.suggest_job_roles(resume_text)
