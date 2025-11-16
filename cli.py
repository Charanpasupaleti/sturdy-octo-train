#!/usr/bin/env python3
"""
Interactive CLI for AI Automation System
Provides a user-friendly command-line interface
"""

import sys
import os
from ai_automation import AIAutomation
from smart_scheduler import AIAssistant


def print_header():
    """Print application header"""
    print("\n" + "=" * 60)
    print("🤖 AI-Powered Automation System")
    print("=" * 60)


def print_menu():
    """Print main menu"""
    print("\nAvailable Commands:")
    print("  1. organize [directory]  - Organize files by type")
    print("  2. analyze [file]        - Analyze code file")
    print("  3. process [text]        - Process text (sentiment, keywords)")
    print("  4. extract [text]        - Extract data (emails, URLs, etc.)")
    print("  5. natural [command]     - Use natural language")
    print("  6. help                  - Show this help")
    print("  7. exit                  - Exit application")


def handle_organize(automation, args):
    """Handle file organization command"""
    directory = args[0] if args else '.'
    print(f"\n📁 Organizing files in: {directory}")
    
    task = automation.add_task(
        "File Organization",
        "file_organization",
        {'directory': directory}
    )
    
    result = automation.execute_task(task['id'])
    
    if result['success']:
        organized = result['organized_files']
        print(f"\n✓ Organization complete!")
        print(f"  Total files: {result['total_files']}")
        for category, files in organized.items():
            if files:
                print(f"  {category.capitalize()}: {len(files)} files")
    else:
        print(f"\n✗ Error: {result.get('error', 'Unknown error')}")


def handle_analyze(automation, args):
    """Handle code analysis command"""
    if not args:
        print("\n✗ Please specify a file to analyze")
        return
    
    file_path = args[0]
    print(f"\n🔍 Analyzing: {file_path}")
    
    if not os.path.exists(file_path):
        print(f"✗ File not found: {file_path}")
        return
    
    task = automation.add_task(
        "Code Analysis",
        "code_analysis",
        {'file_path': file_path}
    )
    
    result = automation.execute_task(task['id'])
    
    if result['success']:
        analysis = result['analysis']
        print(f"\n✓ Analysis complete!")
        print(f"  Lines of code: {analysis['lines_of_code']}")
        print(f"  Functions: {analysis['functions']}")
        print(f"  Classes: {analysis['classes']}")
        print(f"  Imports: {analysis['imports']}")
        print(f"  Comments: {analysis['comments']}")
        print(f"  Complexity score: {analysis['complexity_score']}")
        print(f"  Has documentation: {'Yes' if analysis['has_documentation'] else 'No'}")
    else:
        print(f"\n✗ Error: {result.get('error', 'Unknown error')}")


def handle_process(automation, args):
    """Handle text processing command"""
    if not args:
        print("\n✗ Please provide text to process")
        return
    
    text = ' '.join(args)
    print(f"\n📝 Processing text...")
    
    # Analyze sentiment
    task = automation.add_task(
        "Text Processing",
        "text_processing",
        {'text': text, 'operation': 'sentiment'}
    )
    
    result = automation.execute_task(task['id'])
    
    if result['success']:
        results = result['results']
        print(f"\n✓ Processing complete!")
        print(f"  Sentiment: {results.get('sentiment', 'unknown').upper()}")
        print(f"  Positive indicators: {results.get('positive_score', 0)}")
        print(f"  Negative indicators: {results.get('negative_score', 0)}")
    else:
        print(f"\n✗ Error: {result.get('error', 'Unknown error')}")


def handle_extract(automation, args):
    """Handle data extraction command"""
    if not args:
        print("\n✗ Please provide text to extract data from")
        return
    
    text = ' '.join(args)
    print(f"\n🔎 Extracting data...")
    
    task = automation.add_task(
        "Data Extraction",
        "data_extraction",
        {'text': text, 'data_type': 'all'}
    )
    
    result = automation.execute_task(task['id'])
    
    if result['success']:
        extracted = result['extracted']
        print(f"\n✓ Extraction complete!")
        
        if extracted.get('emails'):
            print(f"  Emails: {', '.join(extracted['emails'])}")
        if extracted.get('urls'):
            print(f"  URLs: {', '.join(extracted['urls'])}")
        if extracted.get('phone_numbers'):
            print(f"  Phone numbers: {', '.join(extracted['phone_numbers'])}")
        if extracted.get('dates'):
            print(f"  Dates: {', '.join(extracted['dates'])}")
        
        if not any(extracted.values()):
            print("  No data found")
    else:
        print(f"\n✗ Error: {result.get('error', 'Unknown error')}")


def handle_natural(assistant, args):
    """Handle natural language command"""
    if not args:
        print("\n✗ Please provide a command")
        return
    
    command = ' '.join(args)
    print(f"\n💬 Understanding: '{command}'")
    
    result = assistant.execute_command(command)
    
    if result['success']:
        print(f"\n✓ Command executed successfully!")
        if 'analysis' in result:
            print(f"  Analysis results available")
        elif 'organized_files' in result:
            print(f"  Files organized: {result['total_files']}")
        elif 'results' in result:
            print(f"  Processing complete")
        elif 'extracted' in result:
            print(f"  Data extracted")
    else:
        print(f"\n✗ {result.get('error', 'Unknown error')}")
        if 'suggestion' in result:
            print(f"  💡 {result['suggestion']}")


def interactive_mode():
    """Run in interactive mode"""
    automation = AIAutomation()
    assistant = AIAssistant()
    
    print_header()
    print("\n👋 Welcome to the AI Automation System!")
    print_menu()
    
    while True:
        try:
            user_input = input("\n> ").strip()
            
            if not user_input:
                continue
            
            parts = user_input.split(maxsplit=1)
            command = parts[0].lower()
            args = parts[1].split() if len(parts) > 1 else []
            
            if command in ['exit', 'quit', 'q']:
                print("\n👋 Goodbye!")
                break
            
            elif command in ['help', 'h', '?']:
                print_menu()
            
            elif command in ['organize', '1']:
                handle_organize(automation, args)
            
            elif command in ['analyze', '2']:
                handle_analyze(automation, args)
            
            elif command in ['process', '3']:
                handle_process(automation, args)
            
            elif command in ['extract', '4']:
                handle_extract(automation, args)
            
            elif command in ['natural', '5']:
                handle_natural(assistant, args)
            
            else:
                print(f"\n✗ Unknown command: {command}")
                print("  Type 'help' for available commands")
        
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n✗ Error: {str(e)}")


def main():
    """Main entry point"""
    if len(sys.argv) > 1:
        # Command-line mode
        automation = AIAutomation()
        assistant = AIAssistant()
        
        command = sys.argv[1].lower()
        args = sys.argv[2:] if len(sys.argv) > 2 else []
        
        if command == 'organize':
            handle_organize(automation, args)
        elif command == 'analyze':
            handle_analyze(automation, args)
        elif command == 'process':
            handle_process(automation, args)
        elif command == 'extract':
            handle_extract(automation, args)
        elif command == 'natural':
            handle_natural(assistant, args)
        else:
            print(f"Unknown command: {command}")
            print("Usage: python cli.py [organize|analyze|process|extract|natural] [args...]")
    else:
        # Interactive mode
        interactive_mode()


if __name__ == '__main__':
    main()
