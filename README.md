# AI Resume Analyzer

An intelligent resume analyzer powered by NVIDIA AI that extracts information from PDF/DOCX resumes and provides comprehensive analysis including skills, experience, education, ATS score, and improvement suggestions.

## Features

- **File Upload**: Support for PDF and DOCX resume formats
- **Text Extraction**: Accurate text extraction from both PDF and DOCX files
- **AI Analysis**: Powered by NVIDIA AI (meta/llama-3.1-8b-instruct) for intelligent analysis
- **Skill Extraction**: Identifies technical and soft skills with confidence scores
- **Education & Certifications**: Extracts degrees, institutions, certifications
- **Projects & Experience**: Parses projects and work history
- **Job Role Recommendations**: Suggests suitable job roles based on profile
- **Skill Gap Analysis**: Identifies missing and recommended skills
- **ATS Score**: Calculates Applicant Tracking System compatibility (0-100)
- **Overall Score**: Comprehensive resume quality score (0-100)
- **Strengths & Weaknesses**: Highlights key strengths and areas for improvement
- **Actionable Suggestions**: Practical improvement recommendations

## Project Structure

```
ai-resume-analyzer/
├── app/
│   ├── main.py           # FastAPI application entry point
│   ├── ai_analyzer.py    # NVIDIA AI integration
│   ├── resume_parser.py  # PDF/DOCX text extraction
│   ├── models.py         # Pydantic data models
│   └── config.py         # Configuration management
├── templates/
│   └── index.html        # Frontend template
├── static/
│   ├── style.css         # Styling
│   └── script.js         # Frontend logic
├── uploads/              # Temporary file storage
├── .env                  # Environment variables (not in git)
├── .env.example          # Example environment file
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

1. **Clone and navigate to project:**
   ```bash
   cd ai-resume-analyzer
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment:**
   ```bash
   copy .env.example .env
   # Edit .env and add your NVIDIA_API_KEY
   ```

5. **Run the application:**
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Open in browser:**
   ```
   http://localhost:8000
   ```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `NVIDIA_API_KEY` | Your NVIDIA API key | Required |
| `NVIDIA_BASE_URL` | NVIDIA API base URL | `https://integrate.api.nvidia.com/v1` |
| `NVIDIA_MODEL` | Model to use | `meta/llama-3.1-8b-instruct` |

## API Endpoints

- `GET /` - Web interface
- `POST /api/analyze` - Upload and analyze resume
- `GET /api/health` - Health check

## Usage

1. Open the web interface at `http://localhost:8000`
2. Click "Choose File" or drag & drop a PDF/DOCX resume
3. Click "Analyze Resume"
4. View comprehensive analysis results

## Technologies

- **Backend**: FastAPI, Python 3.10+
- **AI**: NVIDIA AI (meta/llama-3.1-8b-instruct) via OpenAI-compatible API
- **PDF Processing**: PyMuPDF (fitz)
- **DOCX Processing**: python-docx
- **Validation**: Pydantic v2
- **Frontend**: HTML5, CSS3, Vanilla JS

## Security

- API keys stored in environment variables only
- No persistent storage of uploaded files
- Files deleted immediately after processing
- Input validation on all endpoints

## License

MIT License