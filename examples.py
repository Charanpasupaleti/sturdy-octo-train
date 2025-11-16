"""
Example demonstrations of the AI Automation System
"""

from ai_automation import AIAutomation
from smart_scheduler import AIAssistant, SmartScheduler


def example_1_file_organization():
    """Example 1: Organize files in a directory"""
    print("\n" + "="*60)
    print("Example 1: File Organization")
    print("="*60)
    
    automation = AIAutomation()
    
    task = automation.add_task(
        "Organize Repository Files",
        "file_organization",
        {'directory': '.', 'pattern': 'by_extension'}
    )
    
    result = automation.execute_task(task['id'])
    
    if result['success']:
        print(f"\n✓ Successfully organized {result['total_files']} files")
        print("\nFile categories:")
        for category, files in result['organized_files'].items():
            if files:
                print(f"  {category.capitalize()}: {len(files)} files")
                for f in files[:3]:  # Show first 3 files
                    print(f"    - {f}")
                if len(files) > 3:
                    print(f"    ... and {len(files) - 3} more")


def example_2_code_analysis():
    """Example 2: Analyze code files"""
    print("\n" + "="*60)
    print("Example 2: Code Analysis")
    print("="*60)
    
    automation = AIAutomation()
    
    # Analyze the main automation script
    task = automation.add_task(
        "Analyze AI Automation Code",
        "code_analysis",
        {'file_path': 'ai_automation.py'}
    )
    
    result = automation.execute_task(task['id'])
    
    if result['success']:
        analysis = result['analysis']
        print("\n✓ Code analysis complete!")
        print(f"\n  📊 Metrics:")
        print(f"     Lines of code: {analysis['lines_of_code']}")
        print(f"     Functions: {analysis['functions']}")
        print(f"     Classes: {analysis['classes']}")
        print(f"     Imports: {analysis['imports']}")
        print(f"     Comments: {analysis['comments']}")
        print(f"     Docstrings: {analysis['docstrings']}")
        print(f"\n  🎯 Quality:")
        print(f"     Complexity score: {analysis['complexity_score']}")
        print(f"     Has documentation: {'Yes ✓' if analysis['has_documentation'] else 'No ✗'}")


def example_3_text_processing():
    """Example 3: Process and analyze text"""
    print("\n" + "="*60)
    print("Example 3: Text Processing")
    print("="*60)
    
    automation = AIAutomation()
    
    texts = [
        ("Positive", "This AI automation system is amazing and wonderful! Great job!"),
        ("Negative", "This is terrible and awful. Very disappointing and bad."),
        ("Neutral", "The system processes files and analyzes code automatically.")
    ]
    
    for label, text in texts:
        task = automation.add_task(
            f"Analyze {label} Text",
            "text_processing",
            {'text': text, 'operation': 'sentiment'}
        )
        
        result = automation.execute_task(task['id'])
        
        if result['success']:
            sentiment = result['results']['sentiment']
            pos_score = result['results']['positive_score']
            neg_score = result['results']['negative_score']
            
            print(f"\n  {label} text:")
            print(f"    Sentiment: {sentiment.upper()}")
            print(f"    Positive indicators: {pos_score}")
            print(f"    Negative indicators: {neg_score}")


def example_4_data_extraction():
    """Example 4: Extract structured data"""
    print("\n" + "="*60)
    print("Example 4: Data Extraction")
    print("="*60)
    
    automation = AIAutomation()
    
    sample_text = """
    For more information, contact us at:
    - Email: support@example.com, info@company.org
    - Website: https://example.com and https://company.org
    - Phone: 555-123-4567 or 555.987.6543
    - Important dates: 12/25/2024, 01-01-2025
    """
    
    task = automation.add_task(
        "Extract Contact Information",
        "data_extraction",
        {'text': sample_text, 'data_type': 'all'}
    )
    
    result = automation.execute_task(task['id'])
    
    if result['success']:
        extracted = result['extracted']
        print("\n✓ Data extraction complete!")
        
        if extracted.get('emails'):
            print(f"\n  📧 Emails found: {len(extracted['emails'])}")
            for email in extracted['emails']:
                print(f"     - {email}")
        
        if extracted.get('urls'):
            print(f"\n  🌐 URLs found: {len(extracted['urls'])}")
            for url in extracted['urls']:
                print(f"     - {url}")
        
        if extracted.get('phone_numbers'):
            print(f"\n  📱 Phone numbers found: {len(extracted['phone_numbers'])}")
            for phone in extracted['phone_numbers']:
                print(f"     - {phone}")
        
        if extracted.get('dates'):
            print(f"\n  📅 Dates found: {len(extracted['dates'])}")
            for date in extracted['dates']:
                print(f"     - {date}")


def example_5_natural_language():
    """Example 5: Natural language commands"""
    print("\n" + "="*60)
    print("Example 5: Natural Language Interface")
    print("="*60)
    
    assistant = AIAssistant()
    
    commands = [
        "organize files in current directory",
        "analyze the code quality",
        "extract emails from contact information",
        "check sentiment of customer feedback"
    ]
    
    print("\n💬 Processing natural language commands:\n")
    
    for cmd in commands:
        print(f"  Command: '{cmd}'")
        parsed = assistant.parse_command(cmd)
        
        if parsed:
            print(f"    → Interpreted as: {parsed['task_type']}")
            print(f"    → Parameters: {parsed['parameters']}")
        else:
            print(f"    → Could not parse command")
        print()


def example_6_task_history():
    """Example 6: View task history and export results"""
    print("\n" + "="*60)
    print("Example 6: Task History and Export")
    print("="*60)
    
    automation = AIAutomation()
    
    # Execute a few tasks
    tasks = [
        ("Quick File Check", "file_organization", {'directory': '.'}),
        ("Code Review", "code_analysis", {'file_path': 'ai_automation.py'}),
    ]
    
    for name, task_type, params in tasks:
        task = automation.add_task(name, task_type, params)
        automation.execute_task(task['id'])
    
    # Show task summary
    all_tasks = automation.list_tasks()
    completed = automation.list_tasks('completed')
    
    print(f"\n📊 Task Summary:")
    print(f"   Total tasks: {len(all_tasks)}")
    print(f"   Completed: {len(completed)}")
    
    # Show recent history
    history = automation.get_history(limit=5)
    print(f"\n📜 Recent History (last {len(history)} tasks):")
    for entry in history:
        print(f"   Task {entry['task_id']} at {entry['timestamp']}")
    
    # Export results
    export_result = automation.export_results('/tmp/automation_results.json')
    if export_result['success']:
        print(f"\n💾 Results exported to: {export_result['file']}")


def main():
    """Run all examples"""
    print("\n" + "🤖 AI Automation System - Examples")
    print("=" * 60)
    
    try:
        example_1_file_organization()
        example_2_code_analysis()
        example_3_text_processing()
        example_4_data_extraction()
        example_5_natural_language()
        example_6_task_history()
        
        print("\n" + "=" * 60)
        print("✨ All examples completed successfully!")
        print("=" * 60 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
