#!/usr/bin/env python3
"""
AI-Powered Automation System
Provides intelligent automation capabilities for various tasks
"""

import os
import sys
import json
import re
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional


class AIAutomation:
    """Main AI Automation class for handling intelligent automation tasks"""
    
    def __init__(self):
        self.tasks = []
        self.history = []
        
    def add_task(self, task_name: str, task_type: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Add a new automation task
        
        Args:
            task_name: Name of the task
            task_type: Type of automation (file_organization, code_analysis, etc.)
            parameters: Task-specific parameters
            
        Returns:
            Task details with ID and status
        """
        task = {
            'id': len(self.tasks) + 1,
            'name': task_name,
            'type': task_type,
            'parameters': parameters,
            'status': 'pending',
            'created_at': datetime.now().isoformat(),
            'result': None
        }
        self.tasks.append(task)
        return task
    
    def execute_task(self, task_id: int) -> Dict[str, Any]:
        """
        Execute a specific task by ID
        
        Args:
            task_id: ID of the task to execute
            
        Returns:
            Execution result
        """
        task = next((t for t in self.tasks if t['id'] == task_id), None)
        if not task:
            return {'success': False, 'error': 'Task not found'}
        
        task['status'] = 'running'
        
        try:
            if task['type'] == 'file_organization':
                result = self._organize_files(task['parameters'])
            elif task['type'] == 'code_analysis':
                result = self._analyze_code(task['parameters'])
            elif task['type'] == 'text_processing':
                result = self._process_text(task['parameters'])
            elif task['type'] == 'data_extraction':
                result = self._extract_data(task['parameters'])
            else:
                result = {'success': False, 'error': f"Unknown task type: {task['type']}"}
            
            task['status'] = 'completed' if result.get('success') else 'failed'
            task['result'] = result
            task['completed_at'] = datetime.now().isoformat()
            
            self.history.append({
                'task_id': task_id,
                'timestamp': datetime.now().isoformat(),
                'result': result
            })
            
            return result
        except Exception as e:
            task['status'] = 'failed'
            task['result'] = {'success': False, 'error': str(e)}
            return task['result']
    
    def _organize_files(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Organize files based on AI-driven patterns
        
        Args:
            parameters: Contains 'directory' and optional 'pattern'
            
        Returns:
            Organization results
        """
        directory = parameters.get('directory', '.')
        pattern = parameters.get('pattern', 'by_extension')
        
        organized = {'images': [], 'documents': [], 'code': [], 'data': [], 'other': []}
        
        extensions_map = {
            'images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.ico'],
            'documents': ['.pdf', '.doc', '.docx', '.txt', '.md', '.rtf', '.odt'],
            'code': ['.py', '.js', '.java', '.cpp', '.c', '.h', '.cs', '.go', '.rs', '.rb'],
            'data': ['.json', '.csv', '.xml', '.yaml', '.yml', '.sql', '.db']
        }
        
        if os.path.exists(directory):
            for root, dirs, files in os.walk(directory):
                for file in files:
                    file_path = os.path.join(root, file)
                    ext = os.path.splitext(file)[1].lower()
                    
                    categorized = False
                    for category, extensions in extensions_map.items():
                        if ext in extensions:
                            organized[category].append(file_path)
                            categorized = True
                            break
                    
                    if not categorized:
                        organized['other'].append(file_path)
        
        return {
            'success': True,
            'organized_files': organized,
            'total_files': sum(len(files) for files in organized.values())
        }
    
    def _analyze_code(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze code using AI-driven pattern recognition
        
        Args:
            parameters: Contains 'file_path' or 'code_content'
            
        Returns:
            Analysis results
        """
        file_path = parameters.get('file_path')
        code_content = parameters.get('code_content', '')
        
        if file_path and os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                code_content = f.read()
        
        analysis = {
            'lines_of_code': len(code_content.splitlines()),
            'functions': len(re.findall(r'\bdef\s+\w+\s*\(', code_content)),
            'classes': len(re.findall(r'\bclass\s+\w+', code_content)),
            'imports': len(re.findall(r'^\s*(?:import|from)\s+', code_content, re.MULTILINE)),
            'comments': len(re.findall(r'#.*$', code_content, re.MULTILINE)),
            'docstrings': len(re.findall(r'""".*?"""|\'\'\'.*?\'\'\'', code_content, re.DOTALL))
        }
        
        # Calculate complexity score
        complexity = (
            analysis['functions'] * 2 +
            analysis['classes'] * 3 +
            analysis['lines_of_code'] * 0.1
        )
        
        analysis['complexity_score'] = round(complexity, 2)
        analysis['has_documentation'] = analysis['docstrings'] > 0 or analysis['comments'] > 0
        
        return {'success': True, 'analysis': analysis}
    
    def _process_text(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process text using AI-driven NLP techniques
        
        Args:
            parameters: Contains 'text' and 'operation'
            
        Returns:
            Processing results
        """
        text = parameters.get('text', '')
        operation = parameters.get('operation', 'summarize')
        
        results = {}
        
        if operation == 'summarize':
            sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
            results['sentence_count'] = len(sentences)
            results['word_count'] = len(text.split())
            results['summary'] = sentences[0] if sentences else ''
            
        elif operation == 'extract_keywords':
            words = re.findall(r'\b[a-zA-Z]{4,}\b', text.lower())
            word_freq = {}
            for word in words:
                word_freq[word] = word_freq.get(word, 0) + 1
            
            keywords = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:10]
            results['keywords'] = [word for word, freq in keywords]
            
        elif operation == 'sentiment':
            positive_words = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic']
            negative_words = ['bad', 'poor', 'terrible', 'awful', 'horrible', 'disappointing']
            
            text_lower = text.lower()
            positive_count = sum(1 for word in positive_words if word in text_lower)
            negative_count = sum(1 for word in negative_words if word in text_lower)
            
            if positive_count > negative_count:
                results['sentiment'] = 'positive'
            elif negative_count > positive_count:
                results['sentiment'] = 'negative'
            else:
                results['sentiment'] = 'neutral'
            
            results['positive_score'] = positive_count
            results['negative_score'] = negative_count
        
        return {'success': True, 'results': results}
    
    def _extract_data(self, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract structured data from text using AI patterns
        
        Args:
            parameters: Contains 'text' and 'data_type'
            
        Returns:
            Extracted data
        """
        text = parameters.get('text', '')
        data_type = parameters.get('data_type', 'all')
        
        extracted = {}
        
        if data_type in ['all', 'emails']:
            emails = re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)
            extracted['emails'] = emails
        
        if data_type in ['all', 'urls']:
            urls = re.findall(r'https?://[^\s<>"{}|\\^`\[\]]+', text)
            extracted['urls'] = urls
        
        if data_type in ['all', 'phone_numbers']:
            phones = re.findall(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', text)
            extracted['phone_numbers'] = phones
        
        if data_type in ['all', 'dates']:
            dates = re.findall(r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b', text)
            extracted['dates'] = dates
        
        return {'success': True, 'extracted': extracted}
    
    def get_task_status(self, task_id: int) -> Optional[Dict[str, Any]]:
        """Get status of a specific task"""
        return next((t for t in self.tasks if t['id'] == task_id), None)
    
    def list_tasks(self, status_filter: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        List all tasks, optionally filtered by status
        
        Args:
            status_filter: Optional status to filter by (pending, running, completed, failed)
            
        Returns:
            List of tasks
        """
        if status_filter:
            return [t for t in self.tasks if t['status'] == status_filter]
        return self.tasks
    
    def get_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get execution history
        
        Args:
            limit: Maximum number of history entries to return
            
        Returns:
            List of history entries
        """
        return self.history[-limit:]
    
    def export_results(self, file_path: str) -> Dict[str, Any]:
        """
        Export automation results to a JSON file
        
        Args:
            file_path: Path to save the results
            
        Returns:
            Export status
        """
        try:
            data = {
                'tasks': self.tasks,
                'history': self.history,
                'exported_at': datetime.now().isoformat()
            }
            
            with open(file_path, 'w') as f:
                json.dump(data, f, indent=2)
            
            return {'success': True, 'file': file_path}
        except Exception as e:
            return {'success': False, 'error': str(e)}


def main():
    """Example usage of AI Automation system"""
    automation = AIAutomation()
    
    print("🤖 AI Automation System")
    print("=" * 50)
    
    # Example 1: File Organization
    print("\n1. File Organization Task")
    task1 = automation.add_task(
        "Organize Project Files",
        "file_organization",
        {'directory': '.', 'pattern': 'by_extension'}
    )
    result1 = automation.execute_task(task1['id'])
    print(f"   Organized {result1.get('total_files', 0)} files")
    
    # Example 2: Code Analysis
    print("\n2. Code Analysis Task")
    sample_code = '''
def hello_world():
    """Print hello world"""
    print("Hello, World!")
    
class Example:
    def __init__(self):
        self.value = 42
'''
    task2 = automation.add_task(
        "Analyze Sample Code",
        "code_analysis",
        {'code_content': sample_code}
    )
    result2 = automation.execute_task(task2['id'])
    if result2['success']:
        analysis = result2['analysis']
        print(f"   Lines: {analysis['lines_of_code']}, Functions: {analysis['functions']}, Classes: {analysis['classes']}")
    
    # Example 3: Text Processing
    print("\n3. Text Processing Task")
    task3 = automation.add_task(
        "Extract Keywords",
        "text_processing",
        {
            'text': 'This is an amazing automation system with great features.',
            'operation': 'sentiment'
        }
    )
    result3 = automation.execute_task(task3['id'])
    if result3['success']:
        print(f"   Sentiment: {result3['results'].get('sentiment', 'unknown')}")
    
    # Example 4: Data Extraction
    print("\n4. Data Extraction Task")
    task4 = automation.add_task(
        "Extract Contact Info",
        "data_extraction",
        {
            'text': 'Contact us at info@example.com or visit https://example.com',
            'data_type': 'all'
        }
    )
    result4 = automation.execute_task(task4['id'])
    if result4['success']:
        extracted = result4['extracted']
        print(f"   Emails: {len(extracted.get('emails', []))}, URLs: {len(extracted.get('urls', []))}")
    
    # Show summary
    print("\n" + "=" * 50)
    print(f"✓ Completed {len(automation.list_tasks('completed'))} tasks")
    print(f"✗ Failed {len(automation.list_tasks('failed'))} tasks")
    
    # Export results
    export_result = automation.export_results('automation_results.json')
    if export_result['success']:
        print(f"\n📄 Results exported to: {export_result['file']}")


if __name__ == '__main__':
    main()
