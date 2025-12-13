import os
import sys
from dotenv import load_dotenv

# Hack to make sure we can import from src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.graph.workflow import Workflow

# Load env variables
load_dotenv()

def read_input_file(filepath: str) -> str:
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Input file not found at: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

def main():
    # 1. Get Input
    input_path = "data/input/product.txt"
    try:
        raw_text = read_input_file(input_path)
    except Exception as e:
        print(f"❌ Error reading input: {e}")
        return

    # 2. Instantiate Workflow
    try:
        flow = Workflow()
    except Exception:
        return

    # 3. Run
    final_state = flow.run(raw_text)
    
    # 4. Final Report
    if final_state and final_state.errors:
        print("\n⚠️ System finished with some errors:")
        for err in final_state.errors:
            print(f"- {err}")

if __name__ == "__main__":
    main()