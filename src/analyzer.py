import yaml
from src.models.code_model import CodeModel

class CodeAnalyzer:
    def __init__(self, config_path):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
        self.model = CodeModel(self.config['model_path'])

    def analyze(self, code):
        # Simulate AI analysis
        analysis_results = []
        if "TODO" in code:
            analysis_results.append("Found TODO comment. Consider addressing it.")
        if "FIXME" in code:
            analysis_results.append("Found FIXME comment. Prioritize fixing this.")
        
        # More sophisticated analysis using the loaded model
        model_feedback = self.model.predict(code)
        if model_feedback:
            analysis_results.append(f"AI Model Feedback: {model_feedback}")
            
        if not analysis_results:
            analysis_results.append("No major issues found by AI analysis.")
            
        return analysis_results
