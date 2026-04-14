import argparse
from src.analyzer import CodeAnalyzer
from src.linter import CodeLinter

def main():
    parser = argparse.ArgumentParser(description="AI-Powered Code Reviewer")
    parser.add_argument("--file", type=str, required=True, help="Path to the code file to review")
    parser.add_argument("--config", type=str, default="config/default.yaml", help="Path to the configuration file")
    args = parser.parse_args()

    analyzer = CodeAnalyzer(args.config)
    linter = CodeLinter(args.config)

    with open(args.file, "r") as f:
        code = f.read()

    print(f"\n--- Analyzing {args.file} ---")
    analysis_results = analyzer.analyze(code)
    for result in analysis_results:
        print(f"[ANALYSIS] {result}")

    print(f"\n--- Linting {args.file} ---")
    lint_results = linter.lint(code)
    for result in lint_results:
        print(f"[LINT] {result}")

    print("\nCode review complete.")

if __name__ == "__main__":
    main()
