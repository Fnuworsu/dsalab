#!/usr/bin/env python3
"""
Simple startup script for the University Course Registration System
Run this to start the Flask application
"""

import os
import sys
import subprocess

def main():
    print("🎓 University Course Registration System")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists('app.py'):
        print("Please run this script from the university-registration directory")
        return 1
    
    # Check if virtual environment is set up
    if not os.path.exists('../.venv'):
        try:
            subprocess.run([sys.executable, '-m', 'pip', 'install', 'flask'], check=True)
        except subprocess.CalledProcessError:
            print("   pip install flask")
            return 1
    
    try:
        # Use the virtual environment Python if available
        if os.path.exists('../.venv/bin/python'):
            python_cmd = '../.venv/bin/python'
        else:
            python_cmd = sys.executable
        
        subprocess.run([python_cmd, 'app.py'], check=True)
    except KeyboardInterrupt:
        print("Server stopped. Goodbye!")
    except subprocess.CalledProcessError as e:
        print(f"Error starting the application: {e}")
        return 1
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
