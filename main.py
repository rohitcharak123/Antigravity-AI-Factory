"""
ANTIGRAVITY: Autonomous AI Software Factory
Entry point for the command-line interface.
"""

import sys
import os
from pathlib import Path

# Add src to python path
sys.path.append(str(Path(__file__).parent / "src"))

from engine import ProjectGenerator

def main():
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Antigravity: Generate professional software projects autonomously."
    )
    parser.add_argument(
        "idea",
        nargs="?",
        help="Software idea to generate (e.g., 'A modern finance tracker')"
    )
    parser.add_argument(
        "-o", "--output",
        default="generated_project",
        help="Output directory for the generated project"
    )
    
    args = parser.parse_args()
    
    if not args.idea:
        print("\n🚀 Antigravity Autonomous Software Factory")
        print("Usage: python main.py \"your project idea\"\n")
        return

    generator = ProjectGenerator(output_dir=args.output)
    generator.generate_project(args.idea)

if __name__ == "__main__":
    main()
