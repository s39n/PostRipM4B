import os
from pathlib import Path
import shutil
from typing import Optional
from PostRipM4B import Config, AudioBookConverter, Verbosity

def convert_audiobook(input_dir: str, title: str, author: str, bitrate: str = "64k"):
    """Core logic to convert audiobook."""
    
    # Setup minimal config
    config = Config(
        input_dir=input_dir,
        output_dir=os.path.join(input_dir, "output"),
        title=title,
        author=author,
        bitrate=bitrate,
        verbosity=Verbosity.NORMAL
    )
    
    # Ensure directories exist
    os.makedirs(config.output_dir, exist_ok=True)
    
    # Run conversion
    converter = AudioBookConverter(config)
    converter.run()
    
    return {"status": "success", "output": config.output_dir}
