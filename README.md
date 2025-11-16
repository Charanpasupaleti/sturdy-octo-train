# 🤖 AI-Powered Automation System

An intelligent automation framework that uses AI-driven patterns to automate various tasks including file organization, code analysis, text processing, and data extraction.

## ✨ Features

### Core Capabilities
- **File Organization**: Automatically categorize and organize files by type (images, documents, code, data)
- **Code Analysis**: Analyze code files for complexity, structure, and documentation
- **Text Processing**: Sentiment analysis, keyword extraction, and text summarization
- **Data Extraction**: Extract emails, URLs, phone numbers, and dates from text
- **Smart Scheduling**: Schedule tasks to run once, at intervals, or daily
- **Natural Language Interface**: Use natural language commands to create and execute tasks

### AI-Driven Features
- Pattern recognition for file categorization
- Intelligent code complexity scoring
- NLP-based sentiment analysis
- Automatic data structure extraction
- Natural language command parsing

## 🚀 Quick Start

### Installation

Clone the repository:
```bash
git clone https://github.com/Charanpasupaleti/sturdy-octo-train.git
cd sturdy-octo-train
```

No external dependencies required! The system uses Python's standard library.

### Basic Usage

#### 1. Interactive Mode
Run the CLI in interactive mode:
```bash
python cli.py
```

#### 2. Command-Line Mode
Execute specific tasks directly:
```bash
# Organize files
python cli.py organize /path/to/directory

# Analyze code
python cli.py analyze myfile.py

# Process text sentiment
python cli.py process "This is an amazing project with great features"

# Extract data
python cli.py extract "Contact us at info@example.com or visit https://example.com"

# Natural language commands
python cli.py natural "organize files in current directory"
```

#### 3. Programmatic Usage
```python
from ai_automation import AIAutomation

# Create automation instance
automation = AIAutomation()

# Add and execute a task
task = automation.add_task(
    "Organize Files",
    "file_organization",
    {'directory': '.', 'pattern': 'by_extension'}
)

result = automation.execute_task(task['id'])
print(f"Organized {result['total_files']} files")
```

## 📚 Examples

### File Organization
```python
from ai_automation import AIAutomation

automation = AIAutomation()
task = automation.add_task(
    "Organize Project Files",
    "file_organization",
    {'directory': './my_project'}
)
result = automation.execute_task(task['id'])

# View organized files by category
for category, files in result['organized_files'].items():
    print(f"{category}: {len(files)} files")
```

### Code Analysis
```python
task = automation.add_task(
    "Analyze Code Quality",
    "code_analysis",
    {'file_path': 'my_script.py'}
)
result = automation.execute_task(task['id'])

analysis = result['analysis']
print(f"Complexity Score: {analysis['complexity_score']}")
print(f"Functions: {analysis['functions']}")
print(f"Classes: {analysis['classes']}")
```

### Smart Scheduling
```python
from smart_scheduler import SmartScheduler

scheduler = SmartScheduler()

# Schedule a daily task
scheduler.schedule_task(
    "Daily Backup",
    "file_organization",
    {'directory': './data'},
    schedule_type='daily',
    schedule_time='02:00'
)

# Run the scheduler
scheduler.run_scheduler()
```

### Natural Language Interface
```python
from smart_scheduler import AIAssistant

assistant = AIAssistant()

# Use natural language commands
commands = [
    "organize files in my documents",
    "analyze code in script.py",
    "extract emails from this text"
]

for cmd in commands:
    result = assistant.execute_command(cmd)
    print(result)
```

## 🛠️ API Reference

### AIAutomation Class

Main automation class for task management.

**Methods:**
- `add_task(task_name, task_type, parameters)` - Create a new task
- `execute_task(task_id)` - Execute a specific task
- `get_task_status(task_id)` - Get task status
- `list_tasks(status_filter)` - List all tasks
- `get_history(limit)` - Get execution history
- `export_results(file_path)` - Export results to JSON

**Task Types:**
- `file_organization` - Organize files by type
- `code_analysis` - Analyze code structure
- `text_processing` - Process text (sentiment, keywords, summarize)
- `data_extraction` - Extract structured data

### SmartScheduler Class

Intelligent task scheduler with AI-driven optimization.

**Methods:**
- `schedule_task(...)` - Schedule a task for execution
- `run_scheduler(duration)` - Run the scheduler
- `stop_scheduler()` - Stop the scheduler
- `get_schedule()` - Get all scheduled tasks
- `enable_task(task_id)` - Enable a scheduled task
- `disable_task(task_id)` - Disable a scheduled task

### AIAssistant Class

AI assistant for natural language task creation.

**Methods:**
- `parse_command(natural_language)` - Parse natural language into task
- `execute_command(natural_language)` - Execute a natural language command

## 🎯 Use Cases

1. **Project Organization**: Automatically organize project files by type
2. **Code Quality Monitoring**: Analyze code complexity and documentation
3. **Content Moderation**: Analyze sentiment in user feedback
4. **Data Mining**: Extract contact information from documents
5. **Automated Reporting**: Schedule daily/weekly analysis reports
6. **Developer Productivity**: Quick code analysis and file organization

## 🔧 Configuration

The system is designed to work out-of-the-box with no configuration required. However, you can customize:

- File organization patterns in `ai_automation.py`
- Code analysis metrics in `_analyze_code()` method
- Text processing operations in `_process_text()` method
- Data extraction patterns in `_extract_data()` method

## 📝 Advanced Features

### Custom Task Types

Extend the system with custom task types:

```python
class CustomAutomation(AIAutomation):
    def execute_task(self, task_id):
        task = self.get_task_status(task_id)
        
        if task['type'] == 'custom_type':
            return self._custom_handler(task['parameters'])
        
        return super().execute_task(task_id)
    
    def _custom_handler(self, parameters):
        # Your custom logic here
        return {'success': True, 'data': 'custom result'}
```

### Batch Processing

Process multiple tasks in parallel:

```python
task_ids = []
for file in files:
    task = automation.add_task(f"Analyze {file}", "code_analysis", {'file_path': file})
    task_ids.append(task['id'])

results = [automation.execute_task(tid) for tid in task_ids]
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is open source and available for educational and commercial use.

## 🆘 Support

For questions or issues:
1. Check the examples in this README
2. Review the code documentation
3. Open an issue on GitHub

## 🎉 Acknowledgments

Built with Python's standard library for maximum compatibility and minimal dependencies.

---

**Made with ❤️ and AI**
