import re
import ast
from collections import defaultdict

class ComplexityAnalyzer:
    def __init__(self):
        self.complexity_map = {
            'constant': 'O(1)',
            'linear': 'O(n)',
            'quadratic': 'O(n²)',
            'cubic': 'O(n³)',
            'logarithmic': 'O(log n)',
            'linearithmic': 'O(n log n)',
            'exponential': 'O(2^n)'
        }
        
    def analyze_loop(self, loop_code):
        """
        Analyze a single loop and determine its time complexity
        """
        loop_code = loop_code.strip()
        
        # Check for nested loops
        nested_loops = loop_code.count('for ') + loop_code.count('while ')
        if nested_loops > 1:
            if nested_loops == 2:
                return 'quadratic'
            elif nested_loops == 3:
                return 'cubic'
            else:
                return 'exponential'
        
        # Analyze loop conditions
        if 'for' in loop_code:
            # Check range patterns
            if 'range(n)' in loop_code or 'range(0, n)' in loop_code or 'range(len(' in loop_code:
                return 'linear'
            elif 'range(0, n, 2)' in loop_code or 'range(0, n, k)' in loop_code:
                return 'linear'  # Still O(n) with constant factor
            elif 'range(1, n, i*2)' in loop_code or 'i *= 2' in loop_code:
                return 'logarithmic'
        
        elif 'while' in loop_code:
            if 'n > 0' in loop_code and 'n //= 2' in loop_code:
                return 'logarithmic'
            elif 'i < n' in loop_code:
                return 'linear'
        
        # Default case
        return 'linear'
    
    def calculate_total_complexity(self, complexities):
        """
        Calculate total time complexity from individual loop complexities
        """
        if not complexities:
            return 'constant'
        
        # Count occurrences of each complexity
        comp_count = defaultdict(int)
        for comp in complexities:
            comp_count[comp] += 1
        
        # Determine dominant complexity
        if comp_count.get('exponential', 0) > 0:
            return 'exponential'
        elif comp_count.get('cubic', 0) > 0:
            return 'cubic'
        elif comp_count.get('quadratic', 0) > 0:
            return 'quadratic'
        elif comp_count.get('linearithmic', 0) > 0:
            return 'linearithmic'
        elif comp_count.get('logarithmic', 0) > 0:
            # Multiple logarithmic operations might combine differently
            return 'logarithmic'
        elif comp_count.get('linear', 0) > 0:
            # Multiple linear operations are still linear
            return 'linear'
        else:
            return 'constant'
    
    def extract_loops(self, code):
        """
        Extract loops from the code
        """
        loops = []
        lines = code.split('\n')
        
        current_loop = []
        in_loop = False
        indent_level = 0
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Check if line starts a loop
            if line.startswith('for ') or line.startswith('while '):
                if current_loop and not in_loop:
                    loops.append('\n'.join(current_loop))
                    current_loop = []
                current_loop.append(line)
                in_loop = True
                # Estimate indent level (very basic)
                indent_level = len(line) - len(line.lstrip())
            
            elif in_loop and line:
                # Check if still in the same loop (basic indentation check)
                current_indent = len(line) - len(line.lstrip())
                if current_indent > indent_level:
                    current_loop.append(line)
                else:
                    loops.append('\n'.join(current_loop))
                    current_loop = []
                    in_loop = False
                    # Check if this line starts another loop
                    if line.startswith('for ') or line.startswith('while '):
                        current_loop.append(line)
                        in_loop = True
                        indent_level = current_indent
        
        if current_loop:
            loops.append('\n'.join(current_loop))
        
        return loops
    
    def analyze_code(self, code):
        """
        Main function to analyze code and calculate time complexity
        """
        print("Analyzing code...")
        print("Code to analyze:")
        print(code)
        print("\n" + "="*50 + "\n")
        
        # Extract loops from code
        loops = self.extract_loops(code)
        
        if not loops:
            print("No loops found. Time complexity: O(1)")
            return 'constant'
        
        print(f"Found {len(loops)} loop(s):")
        individual_complexities = []
        
        for i, loop in enumerate(loops, 1):
            complexity = self.analyze_loop(loop)
            individual_complexities.append(complexity)
            print(f"Loop {i}:")
            print(f"Code: {loop}")
            print(f"Time Complexity: {self.complexity_map[complexity]}")
            print("-" * 30)
        
        # Calculate total complexity
        total_complexity = self.calculate_total_complexity(individual_complexities)
        
        print(f"\nTotal Time Complexity: {self.complexity_map[total_complexity]}")
        print(f"Breakdown: {[self.complexity_map[comp] for comp in individual_complexities]}")
        
        return total_complexity

# Example usage and test cases
def main():
    analyzer = ComplexityAnalyzer()
    
    # Test case 1: Simple linear loop
    code1 = """
for i in range(n):
    print(i)
"""
    
    # Test case 2: Nested loops (quadratic)
    code2 = """
for i in range(n):
    for j in range(n):
        print(i, j)
"""
    
    # Test case 3: Logarithmic loop
    code3 = """
i = 1
while i < n:
    print(i)
    i *= 2
"""
    
    # Test case 4: Mixed complexities
    code4 = """
for i in range(n):
    print(i)

j = 1
while j < n:
    print(j)
    j *= 2
"""
    
    # Test case 5: Triple nested loop (cubic)
    code5 = """
for i in range(n):
    for j in range(n):
        for k in range(n):
            print(i, j, k)
"""
    
    test_cases = [
        ("Single Loop", code1),
        ("Nested Loops", code2),
        ("Logarithmic Loop", code3),
        ("Mixed Complexities", code4),
        ("Triple Nested", code5)
    ]
    
    for name, code in test_cases:
        print(f"\n{'='*60}")
        print(f"TEST CASE: {name}")
        print(f"{'='*60}")
        analyzer.analyze_code(code)

# Function to analyze custom code
def analyze_custom_code():
    analyzer = ComplexityAnalyzer()
    
    print("Time Complexity Analyzer")
    print("Enter your Python code (press Enter twice to finish):")
    
    lines = []
    while True:
        line = input()
        if line == "" and lines and lines[-1] == "":
            break
        lines.append(line)
    
    code = "\n".join(lines[:-1])  # Remove the last empty line
    analyzer.analyze_code(code)

if __name__ == "__main__":
    # Run test cases
    main()
    
    # Uncomment the line below to analyze custom code
    # analyze_custom_code()