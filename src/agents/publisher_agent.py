import os
import json
from pydantic import BaseModel

class PublisherAgent:
    def __init__(self, output_dir: str = "data/output"):
        self.output_dir = output_dir
        
        # Ensure the output directory exists
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def save(self, data_model: BaseModel, filename: str):
        """
        Saves a Pydantic model to a JSON file.
        """
        # Construct the full path
        file_path = os.path.join(self.output_dir, filename)
        
        print(f"💾 Publisher is saving {filename}...")
        
        try:
            # Convert Pydantic model to a dictionary
            data_dict = data_model.model_dump() # use .dict() if using Pydantic v1
            
            # Write to file with pretty formatting (indent=2)
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(data_dict, f, indent=2, ensure_ascii=False)
                
            print(f"✅ Saved: {file_path}")
            
        except Exception as e:
            print(f"❌ Publisher Failed to save {filename}: {e}")
            raise e