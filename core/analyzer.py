"""
Resume Analyzer Engine
Uses Google Gemini and LangChain to analyze resumes
"""

import os
from typing import Dict, List, Optional
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class ResumeAnalyzer:
    """AI-powered resume analysis using Google Gemini and LangChain"""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the Resume Analyzer
        
        Args:
            api_key: Google API key (optional, uses env variable if not provided)
        """
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        
        # Initialize Google Gemini LLM
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            google_api_key=self.api_key,
            temperature=0.3
        )
    
    def analyze_resume(self, resume_text: str) -> Dict:
        """
        Comprehensive resume analysis
        
        Args:
            resume_text: Extracted text from resume
            
        Returns:
            Dictionary containing analysis results
        """
        # Overall assessment
        overall_analysis = self._get_overall_assessment(resume_text)
        
        # Extract key information
        key_info = self._extract_key_information(resume_text)
        
        # Identify strengths and weaknesses
        strengths_weaknesses = self._analyze_strengths_weaknesses(resume_text)
        
        # Skill analysis
        skills_analysis = self._analyze_skills(resume_text)
        
        return {
            "overall_assessment": overall_analysis,
            "key_information": key_info,
            "strengths": strengths_weaknesses["strengths"],
            "weaknesses": strengths_weaknesses["weaknesses"],
            "skills_analysis": skills_analysis,
            "recommendations": self._generate_recommendations(resume_text, strengths_weaknesses)
        }
    
    def _get_overall_assessment(self, resume_text: str) -> str:
        """Generate overall resume assessment"""
        prompt = PromptTemplate(
            input_variables=["resume"],
            template="""You are an expert HR professional and resume analyst. Analyze the following resume and provide a comprehensive overall assessment.

Resume:
{resume}

Provide a 3-4 paragraph overall assessment covering:
1. First impression and professionalism
2. Career trajectory and experience level
3. Overall suitability for job market
4. Key highlights

Overall Assessment:"""
        )
        
        chain = prompt | self.llm
        result = chain.invoke({"resume": resume_text}).content
        return result.strip()
    
    def _extract_key_information(self, resume_text: str) -> Dict:
        """Extract structured information from resume"""
        prompt = PromptTemplate(
            input_variables=["resume"],
            template="""Extract key information from this resume in a structured format.

Resume:
{resume}

Extract and return ONLY the following information (use "Not specified" if information is not found):
- Name:
- Email:
- Phone:
- Location:
- Years of Experience:
- Current/Latest Role:
- Education:
- Key Skills (top 5):

Extracted Information:"""
        )
        
        chain = prompt | self.llm
        result = chain.invoke({"resume": resume_text}).content
        
        # Parse the result into a dictionary
        info_dict = {}
        for line in result.strip().split('\n'):
            if ':' in line:
                key, value = line.split(':', 1)
                info_dict[key.strip().replace('- ', '')] = value.strip()
        
        return info_dict
    
    def _analyze_strengths_weaknesses(self, resume_text: str) -> Dict:
        """Identify resume strengths and weaknesses"""
        prompt = PromptTemplate(
            input_variables=["resume"],
            template="""Analyze this resume and identify its key strengths and weaknesses.

Resume:
{resume}

Provide:
STRENGTHS: (List 4-5 key strengths with brief explanations)
WEAKNESSES: (List 3-4 areas for improvement with brief explanations)

Analysis:"""
        )
        
        chain = prompt | self.llm
        result = chain.invoke({"resume": resume_text}).content
        
        # Parse strengths and weaknesses
        sections = result.strip().split('WEAKNESSES:')
        strengths_text = sections[0].replace('STRENGTHS:', '').strip()
        weaknesses_text = sections[1].strip() if len(sections) > 1 else ""
        
        strengths = [s.strip() for s in strengths_text.split('\n') if s.strip() and s.strip()[0].isdigit()]
        weaknesses = [w.strip() for w in weaknesses_text.split('\n') if w.strip() and w.strip()[0].isdigit()]
        
        return {
            "strengths": strengths,
            "weaknesses": weaknesses
        }
    
    def _analyze_skills(self, resume_text: str) -> Dict:
        """Analyze skills and competencies"""
        prompt = PromptTemplate(
            input_variables=["resume"],
            template="""Analyze the skills mentioned in this resume and categorize them.

Resume:
{resume}

Categorize skills into:
1. Technical Skills:
2. Soft Skills:
3. Tools & Technologies:
4. Domain Expertise:
5. Missing High-Demand Skills (based on the candidate's experience level):

Skills Analysis:"""
        )
        
        chain = prompt | self.llm
        result = chain.invoke({"resume": resume_text}).content
        
        return result.strip()
    
    def _generate_recommendations(self, resume_text: str, strengths_weaknesses: Dict) -> List[str]:
        """Generate actionable recommendations"""
        prompt = PromptTemplate(
            input_variables=["resume", "weaknesses"],
            template="""Based on this resume and identified weaknesses, provide 5-7 specific, actionable recommendations to improve the resume.

Resume:
{resume}

Identified Weaknesses:
{weaknesses}

Provide concrete recommendations that will make this resume more competitive. Focus on:
- Content improvements
- Structure and formatting
- Missing information
- Impact and achievements
- Keywords and optimization

Recommendations (number each):"""
        )
        
        chain = prompt | self.llm
        weaknesses_str = '\n'.join(strengths_weaknesses.get('weaknesses', []))
        result = chain.invoke({"resume": resume_text, "weaknesses": weaknesses_str}).content
        
        # Parse recommendations
        recommendations = [r.strip() for r in result.strip().split('\n') if r.strip() and r.strip()[0].isdigit()]
        
        return recommendations
    
    def generate_career_roadmap(self, resume_text: str, target_role: Optional[str] = None) -> str:
        """
        Generate personalized career roadmap
        
        Args:
            resume_text: Extracted resume text
            target_role: Optional target role/position
            
        Returns:
            Career roadmap as formatted text
        """
        target_clause = f"for transitioning to a {target_role} role" if target_role else "for career advancement"
        
        prompt = PromptTemplate(
            input_variables=["resume", "target"],
            template="""Based on this resume, create a personalized career development roadmap {target}.

Resume:
{resume}

Provide a structured career roadmap with:
1. Current Position Assessment (1-2 sentences)
2. Short-term Goals (3-6 months) - List 3-4 specific goals
3. Medium-term Goals (6-12 months) - List 3-4 specific goals
4. Long-term Goals (1-2 years) - List 2-3 specific goals
5. Recommended Skills to Acquire - List 5-6 specific skills
6. Recommended Certifications/Courses - List 3-4 recommendations
7. Networking Strategies - List 2-3 strategies

Career Roadmap:"""
        )
        
        chain = prompt | self.llm
        result = chain.invoke({"resume": resume_text, "target": target_clause}).content
        
        return result.strip()


# Convenience function
def analyze_resume_text(resume_text: str, api_key: Optional[str] = None) -> Dict:
    """
    Convenience function to analyze resume
    
    Args:
        resume_text: Extracted resume text
        api_key: Optional OpenAI API key
        
    Returns:
        Analysis results dictionary
    """
    analyzer = ResumeAnalyzer(api_key=api_key)
    return analyzer.analyze_resume(resume_text)
