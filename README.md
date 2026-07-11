# 🎓 Nova AI Learning Buddy - Premium Edition v3.0

A modular, production-ready AI-powered learning platform built with Streamlit and Groq AI. Transform how you learn with personalized AI tutoring, quiz generation, study plans, and more!

## ✨ Features

### 🎯 8 Premium Learning Activities
- **Explain Concept** - Deep-dive explanations with real-world examples
- **Real-Life Example** - Practical scenarios that make concepts stick
- **Generate Quiz** - Auto-generated quizzes to test your knowledge
- **Evaluate Answer** - Detailed feedback on your responses
- **Ask Anything** - Get answers to any question
- **Study Plan** - Personalized 4-week learning roadmap
- **Flashcards** - Interactive flashcard generation
- **Interview Questions** - Professional interview preparation

### 🌟 Premium Features
- ✅ Glass-morphism UI with smooth animations
- ✅ Real-time response generation
- ✅ Session history and export
- ✅ Customizable difficulty and learning styles
- ✅ Response downloading and copying
- ✅ Chat view for conversation history
- ✅ Responsive design for all devices
- ✅ Advanced error handling and retries

### 📊 Customization Options
- **Difficulty:** Beginner, Intermediate, Advanced
- **Learning Styles:** Visual, Practical, Exam-Oriented, Conceptual
- **Explanation Length:** Short, Medium, Detailed
- **Study Tips:** Toggle to include learning hacks and memory tricks

## 📁 Project Structure

```
AI-Learn-Buddy/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── .env                            # Environment variables
│
├── config/
│   ├── __init__.py
│   ├── constants.py               # Application constants
│   └── settings.py                # Configuration management
│
├── services/
│   ├── __init__.py
│   ├── groq_service.py            # Groq API service
│   ├── prompt_service.py          # Prompt engineering
│   └── parser_service.py          # Response parsing
│
├── components/
│   ├── __init__.py
│   ├── styles.py                  # Premium CSS styling
│   ├── header.py                  # Header component
│   ├── sidebar.py                 # Sidebar navigation
│   ├── metrics.py                 # Metrics display
│   ├── response_renderer.py       # Response rendering
│   └── footer.py                  # Footer component
│
├── utils/
│   ├── __init__.py
│   ├── session.py                 # Session management
│   ├── validators.py              # Input validation
│   └── helpers.py                 # Helper functions
│
└── assets/
    └── [images, animations, resources]
```

## 🚀 Installation

### Prerequisites
- Python 3.8+
- Groq API key from [Groq Console](https://console.groq.com)

### Setup Steps

1. **Clone or download the project:**
```bash
cd AI-Learn-Buddy
```

2. **Create a virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Create `.env` file:**
```bash
echo GROQ_API_KEY=your_api_key_here > .env
```

5. **Run the application:**
```bash
streamlit run app.py
```

6. **Open in browser:**
```
http://localhost:8501
```

## 🎮 Usage Guide

### Getting Started
1. Enter a topic or question in the input field
2. Select an activity from the sidebar
3. Customize your preferences:
   - Difficulty level
   - Learning style
   - Response length
   - Include learning tips
4. Click "🚀 Generate AI Response"
5. View, download, or copy the response

### Workflow Examples

#### Learning a New Concept
1. Select "Explain Concept"
2. Set difficulty to "Beginner"
3. Choose "Visual" learning style
4. Enable learning tips
5. Submit your topic

#### Preparing for Interview
1. Select "Interview Questions"
2. Set difficulty to "Advanced"
3. Enter the topic area
4. Review generated questions
5. Export as JSON for later review

#### Self-Assessment
1. Select "Evaluate Answer"
2. Paste student answer
3. Set difficulty to match context
4. Get detailed feedback
5. Use for improvement planning

## 🔧 Configuration

### Environment Variables
```env
GROQ_API_KEY=your_api_key_here
DEBUG_MODE=False
LOG_LEVEL=INFO
```

### Constants (config/constants.py)
Customize:
- Supported models
- Activity types
- Difficulty levels
- Learning styles
- Colors and theme

## 📚 Core Modules

### Services

#### GroqService
- API key management
- Model initialization
- Response generation with retry logic
- Error handling and timeout management

#### PromptService
- Premium prompt engineering
- Activity-specific templates
- Dynamic prompt building
- Optimization for different learning styles

#### ParserService
- Response formatting
- Section extraction
- Reading time estimation
- Word count analysis

### Components

#### Styles
- Premium CSS with glass-morphism
- Animations and transitions
- Responsive design
- Dark theme with gradient accents

#### Sidebar
- Activity selection
- Preference customization
- Session management
- Export functionality

#### ResponseRenderer
- Markdown formatting
- Response statistics
- Download/copy buttons
- Chat view toggle

### Utils

#### Session
- State management
- History tracking
- Chat history
- Statistics

#### Validators
- Input validation
- Format checking
- Length limits

#### Helpers
- Message formatting
- Statistics calculation
- Emoji management
- Response utilities

## 🎨 Premium UI/UX

### Design Features
- **Glass Morphism:** Frosted glass effect with backdrop blur
- **Animations:** Smooth transitions and floating effects
- **Gradients:** Beautiful linear and radial gradients
- **Dark Theme:** Eye-friendly dark background
- **Responsive:** Works on all screen sizes

### Color Palette
- Primary: `#2563eb` (Blue)
- Secondary: `#7c3aed` (Purple)
- Success: `#22c55e` (Green)
- Warning: `#f59e0b` (Amber)
- Danger: `#ef4444` (Red)

## 📊 Features Breakdown

### Response Generation
- **Retry Logic:** 3 attempts with exponential backoff
- **Timeout:** 30-second timeout per request
- **Error Handling:** Specific error messages for common issues
- **Temperature:** Adaptive temperature based on activity

### History Management
- **Persistent:** Stored in session state
- **Export:** Download as JSON
- **Preview:** Quick access to recent responses
- **Statistics:** Track learning progress

### Customization
- **Difficulty Levels:** 3 options (Beginner to Advanced)
- **Learning Styles:** 4 options (Visual to Exam-Oriented)
- **Response Length:** 3 tiers (Short to Detailed)
- **Tips Toggle:** Include/exclude learning tricks

## 🔐 Security & Performance

### Security
- API key validation
- Input sanitization
- Rate limiting ready
- Error message sanitization

### Performance
- Lazy loading of components
- Efficient session management
- Optimized CSS delivery
- Caching ready

## 📈 Future Enhancements

- [ ] Multiple language support
- [ ] Advanced analytics dashboard
- [ ] Collaborative learning features
- [ ] Mobile app version
- [ ] Voice input/output
- [ ] Integration with educational platforms
- [ ] Community features
- [ ] Advanced scheduling

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is open source. See LICENSE file for details.

## 🆘 Troubleshooting

### API Key Issues
- ✅ Verify API key in `.env` file
- ✅ Check quota at https://console.groq.com
- ✅ Ensure key has API access enabled

### Quota Exceeded
- ✅ Wait 60 seconds before retrying
- ✅ Check your billing limits
- ✅ Try with shorter prompts

### Streamlit Issues
- ✅ Clear cache: `streamlit cache clear`
- ✅ Restart server and browser
- ✅ Check port 8501 is available

## 📞 Support

- 📧 Email: support@novalearning.io
- 💬 Discord: [Join Community](https://discord.gg/novalearning)
- 📖 Documentation: [Full Docs](https://docs.novalearning.io)
- 🐛 Report Issues: [GitHub Issues](https://github.com/Ramya-Ramadoss/AI-Learn-Buddy/issues)

## 🎉 Acknowledgments

Built with:
- **Streamlit** - Web framework
- **Groq AI** - AI model
- **Python** - Programming language

## 📝 Changelog

### v3.0 (Current)
- ✨ Complete modular refactoring
- ✨ Premium UI with glass-morphism
- ✨ Advanced error handling
- ✨ Response statistics
- ✨ Improved prompt engineering

### v2.0
- Added multiple activities
- Enhanced CSS styling
- History management

### v1.0
- Initial release
- Basic explain functionality

---

**Made with ❤️ for better learning • Elevate Your Knowledge with Nova** 🚀
