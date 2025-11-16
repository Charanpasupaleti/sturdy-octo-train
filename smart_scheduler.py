#!/usr/bin/env python3
"""
AI-Powered Task Scheduler
Automatically schedules and executes tasks based on intelligent patterns
"""

import json
import time
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
from ai_automation import AIAutomation


class SmartScheduler:
    """Intelligent task scheduler with AI-driven optimization"""
    
    def __init__(self):
        self.automation = AIAutomation()
        self.schedule = []
        self.running = False
        
    def schedule_task(self, task_name: str, task_type: str, parameters: Dict[str, Any],
                     schedule_type: str = 'once', interval: Optional[int] = None,
                     schedule_time: Optional[str] = None) -> Dict[str, Any]:
        """
        Schedule a task for execution
        
        Args:
            task_name: Name of the task
            task_type: Type of automation task
            parameters: Task parameters
            schedule_type: 'once', 'interval', or 'daily'
            interval: Interval in seconds for recurring tasks
            schedule_time: Time for daily scheduled tasks (HH:MM format)
            
        Returns:
            Scheduled task details
        """
        task = self.automation.add_task(task_name, task_type, parameters)
        
        schedule_entry = {
            'task_id': task['id'],
            'schedule_type': schedule_type,
            'interval': interval,
            'schedule_time': schedule_time,
            'last_run': None,
            'next_run': self._calculate_next_run(schedule_type, interval, schedule_time),
            'enabled': True
        }
        
        self.schedule.append(schedule_entry)
        return schedule_entry
    
    def _calculate_next_run(self, schedule_type: str, interval: Optional[int],
                           schedule_time: Optional[str]) -> str:
        """Calculate next run time for a scheduled task"""
        now = datetime.now()
        
        if schedule_type == 'once':
            return now.isoformat()
        elif schedule_type == 'interval' and interval:
            return (now + timedelta(seconds=interval)).isoformat()
        elif schedule_type == 'daily' and schedule_time:
            time_parts = schedule_time.split(':')
            scheduled = now.replace(hour=int(time_parts[0]), minute=int(time_parts[1]), second=0)
            if scheduled <= now:
                scheduled += timedelta(days=1)
            return scheduled.isoformat()
        
        return now.isoformat()
    
    def run_scheduler(self, duration: Optional[int] = None):
        """
        Run the scheduler
        
        Args:
            duration: Optional duration in seconds to run the scheduler
        """
        self.running = True
        start_time = time.time()
        
        print("🚀 Smart Scheduler started")
        
        while self.running:
            current_time = datetime.now()
            
            for entry in self.schedule:
                if not entry['enabled']:
                    continue
                
                next_run = datetime.fromisoformat(entry['next_run'])
                
                if current_time >= next_run:
                    print(f"⚡ Executing scheduled task: {entry['task_id']}")
                    result = self.automation.execute_task(entry['task_id'])
                    
                    entry['last_run'] = current_time.isoformat()
                    
                    if entry['schedule_type'] == 'once':
                        entry['enabled'] = False
                    else:
                        entry['next_run'] = self._calculate_next_run(
                            entry['schedule_type'],
                            entry['interval'],
                            entry['schedule_time']
                        )
            
            # Check if duration limit reached
            if duration and (time.time() - start_time) >= duration:
                break
            
            time.sleep(1)  # Check every second
        
        print("🛑 Smart Scheduler stopped")
    
    def stop_scheduler(self):
        """Stop the scheduler"""
        self.running = False
    
    def get_schedule(self) -> List[Dict[str, Any]]:
        """Get all scheduled tasks"""
        return self.schedule
    
    def enable_task(self, task_id: int):
        """Enable a scheduled task"""
        for entry in self.schedule:
            if entry['task_id'] == task_id:
                entry['enabled'] = True
                return True
        return False
    
    def disable_task(self, task_id: int):
        """Disable a scheduled task"""
        for entry in self.schedule:
            if entry['task_id'] == task_id:
                entry['enabled'] = False
                return True
        return False


class AIAssistant:
    """AI Assistant for natural language task creation"""
    
    def __init__(self):
        self.automation = AIAutomation()
        self.command_patterns = {
            'organize': ['organize', 'sort', 'arrange', 'categorize'],
            'analyze': ['analyze', 'examine', 'review', 'inspect'],
            'process': ['process', 'handle', 'parse', 'transform'],
            'extract': ['extract', 'find', 'get', 'retrieve']
        }
    
    def parse_command(self, natural_language: str) -> Optional[Dict[str, Any]]:
        """
        Parse natural language command into structured task
        
        Args:
            natural_language: User's command in natural language
            
        Returns:
            Parsed task details or None if unable to parse
        """
        command_lower = natural_language.lower()
        
        # Detect task type
        task_type = None
        for action, keywords in self.command_patterns.items():
            if any(keyword in command_lower for keyword in keywords):
                if action == 'organize':
                    task_type = 'file_organization'
                elif action == 'analyze':
                    task_type = 'code_analysis'
                elif action == 'process':
                    task_type = 'text_processing'
                elif action == 'extract':
                    task_type = 'data_extraction'
                break
        
        if not task_type:
            return None
        
        # Build parameters based on command
        parameters = {}
        
        if task_type == 'file_organization':
            parameters['directory'] = '.'
            if 'in' in command_lower or 'from' in command_lower:
                words = command_lower.split()
                for i, word in enumerate(words):
                    if word in ['in', 'from'] and i + 1 < len(words):
                        parameters['directory'] = words[i + 1]
        
        elif task_type == 'code_analysis':
            # Look for file references
            words = natural_language.split()
            for word in words:
                if word.endswith('.py') or word.endswith('.js'):
                    parameters['file_path'] = word
        
        elif task_type == 'text_processing':
            if 'sentiment' in command_lower:
                parameters['operation'] = 'sentiment'
            elif 'keyword' in command_lower:
                parameters['operation'] = 'extract_keywords'
            else:
                parameters['operation'] = 'summarize'
        
        elif task_type == 'data_extraction':
            if 'email' in command_lower:
                parameters['data_type'] = 'emails'
            elif 'url' in command_lower or 'link' in command_lower:
                parameters['data_type'] = 'urls'
            elif 'phone' in command_lower:
                parameters['data_type'] = 'phone_numbers'
            else:
                parameters['data_type'] = 'all'
        
        return {
            'task_name': natural_language[:50],
            'task_type': task_type,
            'parameters': parameters
        }
    
    def execute_command(self, natural_language: str) -> Dict[str, Any]:
        """
        Execute a natural language command
        
        Args:
            natural_language: User's command
            
        Returns:
            Execution result
        """
        parsed = self.parse_command(natural_language)
        
        if not parsed:
            return {
                'success': False,
                'error': 'Could not understand the command',
                'suggestion': 'Try commands like: "organize files", "analyze code", "extract emails"'
            }
        
        task = self.automation.add_task(
            parsed['task_name'],
            parsed['task_type'],
            parsed['parameters']
        )
        
        result = self.automation.execute_task(task['id'])
        return result


def main():
    """Example usage of Smart Scheduler and AI Assistant"""
    
    # Demo 1: Smart Scheduler
    print("=" * 60)
    print("🤖 AI Automation - Smart Scheduler Demo")
    print("=" * 60)
    
    scheduler = SmartScheduler()
    
    # Schedule immediate task
    scheduler.schedule_task(
        "Quick File Check",
        "file_organization",
        {'directory': '.'},
        schedule_type='once'
    )
    
    print("\n✓ Task scheduled")
    print("📅 Schedule:")
    for entry in scheduler.get_schedule():
        print(f"   Task {entry['task_id']}: Next run at {entry['next_run']}")
    
    # Run scheduler for 3 seconds
    print("\n⏳ Running scheduler for 3 seconds...")
    scheduler.run_scheduler(duration=3)
    
    # Demo 2: AI Assistant
    print("\n" + "=" * 60)
    print("🤖 AI Assistant - Natural Language Processing Demo")
    print("=" * 60)
    
    assistant = AIAssistant()
    
    commands = [
        "organize files in current directory",
        "analyze code quality",
        "extract emails from text"
    ]
    
    for cmd in commands:
        print(f"\n💬 Command: '{cmd}'")
        result = assistant.execute_command(cmd)
        if result['success']:
            print(f"   ✓ Success")
        else:
            print(f"   ✗ Error: {result.get('error', 'Unknown error')}")
    
    print("\n" + "=" * 60)
    print("✨ Demo completed!")


if __name__ == '__main__':
    main()
