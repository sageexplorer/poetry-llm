# 📖 Poetry Analyzer

> An AI-powered poetry analysis tool that uses LLMs to unlock deeper understanding of poetic works

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![LangChain](https://img.shields.io/badge/LangChain-latest-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🌟 Overview

This project uses advanced Large Language Models to analyze poetry across multiple dimensions including theme, structure, literary devices, historical context, and emotional tone. Whether you're a student, teacher, researcher, or poetry enthusiast, this tool helps unlock deeper understanding and appreciation of poetic works.

The analyzer accepts poetry as **direct text input** or **URL** and provides structured, multi-level analysis using Pydantic models for type-safe outputs.

## ✨ Features

- **🔗 Flexible Input**: Analyze poetry from text or web URLs
- **📊 Multi-Level Analysis**: Surface, intermediate, or deep analysis modes
- **🎯 Structured Output**: Type-safe analysis using Pydantic models
- **🎨 Literary Devices**: Automatic detection of metaphor, alliteration, imagery, and more
- **📈 Thematic Analysis**: Identify core themes, motifs, and symbolic elements
- **🏗️ Structural Breakdown**: Meter, rhyme scheme, stanza structure, and form
- **🎭 Tone & Mood**: Sentiment analysis and emotional landscape mapping
- **📚 Historical Context**: Cultural and historical background information
- **🔄 Comparative Analysis**: Compare multiple poems or analyze patterns across a poet's work
- **📖 Educational Explanations**: Line-by-line explanations suitable for various learning levels

## 🏗️ Tech Stack

- **LLM Provider**: OpenAI GPT-4 / Anthropic Claude
- **Orchestration**: LangChain for LLM workflow management
- **Data Validation**: Pydantic v2 for structured outputs
- **Backend**: Python 3.9+
- **Web Scraping**: BeautifulSoup4 for URL content extraction
- **API**: Optional FastAPI server for programmatic access

## 🚀 Getting Started

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/poetry-analyzer.git
cd poetry-analyzer

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Add your API key to .env
```

### Configuration

Create a `.env` file with your API credentials:

```env
# LLM Provider (choose one)
OPENAI_API_KEY=your_openai_key_here
# or
ANTHROPIC_API_KEY=your_anthropic_key_here

# Analysis Settings
DEFAULT_ANALYSIS_LEVEL=intermediate
MAX_TOKENS=2000
TEMPERATURE=0.7
```

### Basic Usage

```python
from poetry_analyzer import PoetryAnalyzer

# Initialize analyzer
analyzer = PoetryAnalyzer(
    model="gpt-4",
    analysis_level="intermediate"
)

# Analyze from text
poem_text = """
Two roads diverged in a yellow wood,
And sorry I could not travel both...
"""
result = analyzer.analyze_text(poem_text)

# Analyze from URL
result = analyzer.analyze_url(
    "https://www.poetryfoundation.org/poems/44272/the-road-not-taken"
)

# Access structured results
print(result.themes)
print(result.literary_devices)
print(result.tone_analysis)
```

## 📊 Analysis Levels

### Surface Level
- Basic structure (lines, stanzas, syllable count)
- Rhyme scheme identification
- Obvious literary devices
- Primary tone/mood

### Intermediate Level
- Detailed literary device analysis
- Theme identification
- Imagery and symbolism
- Historical/cultural context
- Comparative patterns

### Deep Level
- Comprehensive thematic exploration
- Psychological interpretation
- Intertextual connections
- Philosophical implications
- Critical theory perspectives

## 📝 Pydantic Models

The analyzer uses structured Pydantic models for type-safe outputs:

```python
from pydantic import BaseModel, Field
from typing import List, Optional

class LiteraryDevice(BaseModel):
    device_type: str
    examples: List[str]
    explanation: str

class ThemeAnalysis(BaseModel):
    primary_themes: List[str]
    secondary_themes: List[str]
    symbolic_elements: List[str]

class PoemAnalysis(BaseModel):
    title: Optional[str]
    author: Optional[str]
    structure: StructureAnalysis
    literary_devices: List[LiteraryDevice]
    themes: ThemeAnalysis
    tone_mood: ToneMoodAnalysis
    interpretation: str
    confidence_score: float = Field(ge=0, le=1)
```

## 🖥️ CLI Usage

```bash
# Analyze from file
python main.py analyze --file poem.txt --level deep

# Analyze from URL
python main.py analyze --url "https://example.com/poem" --level intermediate

# Batch processing
python main.py batch --input poems.json --output results/

# Export to different formats
python main.py analyze --file poem.txt --output json
python main.py analyze --file poem.txt --output markdown
```

## 🌐 API Server (Optional)

Start the FastAPI server for HTTP access:

```bash
uvicorn api:app --reload
```

Example API request:

```bash
curl -X POST "http://localhost:8000/analyze" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Shall I compare thee to a summer day?",
    "level": "intermediate"
  }'
```

## 📚 Use Cases

- 📖 Literary education and homework assistance
- 👨‍🏫 Teaching aid for poetry courses
- 🔬 Academic research and literary criticism
- ✍️ Writing workshops and creative writing courses
- 🎯 Comparative literature studies
- 📱 Integration into learning platforms

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Poetry Foundation](https://www.poetryfoundation.org/) for inspiration
- [LangChain](https://www.langchain.com/) community for excellent tooling
- All the poets whose works inspire analysis

## 📧 Contact

Project Link: [https://github.com/yourusername/poetry-analyzer](https://github.com/yourusername/poetry-analyzer)

---

<div align="center">

*"Poetry is when an emotion has found its thought and the thought has found words."* - Robert Frost

</div>
