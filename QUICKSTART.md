# Quick Start Guide

## Installation

1. **Install Python Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set Up OpenAI API Key**
   - Copy `.env.example` to `.env`
   - Add your OpenAI API key to the `.env` file:
     ```
     OPENAI_API_KEY=sk-your-key-here
     ```
   - Get your API key from: https://platform.openai.com/api-keys

3. **Run the Application**
   ```bash
   streamlit run app.py
   ```

## Features Guide

### 1. Resume Analysis
- Upload your resume PDF
- Get comprehensive analysis including:
  - Overall assessment
  - Key information extraction
  - Strengths and weaknesses
  - Skills analysis
  - Improvement recommendations

### 2. ATS Checker
- Check how well your resume works with Applicant Tracking Systems
- Get a detailed score breakdown:
  - Format score
  - Keyword optimization
  - Structure quality
  - Content assessment
- Receive specific suggestions to improve ATS compatibility

### 3. Job Matcher
- Paste any job description
- Get an alignment score (0-100)
- See your matching strengths
- Identify skill gaps
- Get tailored recommendations for that specific job

### 4. Career Roadmap
- Generate a personalized career development plan
- Optionally specify a target role
- Get short-term, medium-term, and long-term goals
- Receive skill acquisition recommendations
- Get suggested certifications and courses

## Tips for Best Results

### Resume Tips
- Use standard section headers (Experience, Education, Skills)
- Include quantifiable achievements with numbers
- Use action verbs (achieved, managed, developed, etc.)
- Keep formatting simple and clean
- Include contact information

### ATS Optimization
- Avoid tables, images, and complex formatting
- Use standard fonts
- Include relevant keywords from job descriptions
- Use standard section names
- Save as PDF for best compatibility

### Job Matching
- Copy the complete job description
- Include both required and preferred qualifications
- The more detailed the job description, the better the analysis

## Troubleshooting

### "OpenAI API key not found"
- Ensure you've created a `.env` file in the project root
- Check that the key is formatted correctly: `OPENAI_API_KEY=your-key`
- Restart the Streamlit app after adding the key

### "Failed to extract text from PDF"
- Ensure the PDF is not password-protected
- Try converting your resume to a new PDF
- Check that text is selectable in the PDF (not an image)

### Slow Analysis
- Analysis typically takes 30-60 seconds
- Using GPT-4 provides best results but is slower
- Ensure stable internet connection

## Sample Workflow

1. **Initial Upload**: Upload your resume PDF
2. **Run Analysis**: Start with Resume Analysis to understand your current profile
3. **Check ATS**: Run ATS Checker to ensure your resume is machine-readable
4. **Match Jobs**: Use Job Matcher with real job descriptions you're interested in
5. **Plan Career**: Generate a Career Roadmap for long-term planning

## API Usage Notes

- Each analysis makes multiple API calls to OpenAI
- GPT-4 is more expensive but provides better results
- Expected cost per analysis: $0.05 - $0.20
- Consider usage limits on your OpenAI account

## Data Privacy

- No resume data is stored permanently
- All processing happens in your session
- Data is sent to OpenAI API for analysis
- Clear your session by refreshing the page

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review OpenAI API documentation
3. Ensure all dependencies are installed correctly
4. Check Python version compatibility (3.8+)
