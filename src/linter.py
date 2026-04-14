import yaml

class CodeLinter:
    def __init__(self, config_path):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
        self.style_guide = self.config.get('style_guide', 'PEP8')

    def lint(self, code):
        lint_results = []
        lines = code.split('\n')
        for i, line in enumerate(lines):
            # Example linting rules
            if len(line) > 80 and self.style_guide == 'PEP8':
                lint_results.append(f"Line {i+1}: Line too long ({len(line)} > 80 characters).")
            if "  " in line and self.style_guide == 'PEP8':
                lint_results.append(f"Line {i+1}: Found multiple spaces. Use tabs or single spaces consistently.")
            if line.endswith(' '):
                lint_results.append(f"Line {i+1}: Trailing whitespace found.")
        
        if not lint_results:
            lint_results.append("No linting issues found.")
            
        return lint_results
