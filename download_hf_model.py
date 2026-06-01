import os
import sys
from pathlib import Path

def setup_huggingface():
    """Ensure huggingface-hub is installed and imported correctly."""
    try:
        from huggingface_hub import snapshot_download
        return snapshot_download
    except ImportError:
        print("[-] Installing 'huggingface_hub' dependency...")
        import subprocess
        try:
            subprocess.run([sys.executable, "-m", "pip", "install", "huggingface-hub"], check=True)
            from huggingface_hub import snapshot_download
            print("[+] Successfully installed 'huggingface_hub'.")
            return snapshot_download
        except Exception as e:
            print(f"[-] Failed to install 'huggingface_hub': {e}")
            print("[-] Please run 'pip install huggingface-hub' manually before running this script.")
            sys.exit(1)

def main():
    print("=" * 70)
    print("🌐 Multilingual RAG Chatbot - Local Model Downloader")
    print("=" * 70)
    print("This script will download the required AI models from Hugging Face")
    print("and place them in the correct directory for offline local execution.")
    print("-" * 70)

    # 1. Initialize huggingface-hub downloader
    snapshot_download = setup_huggingface()

    # 2. Check if Hugging Face authentication is needed (since ai4bharat models are gated)
    # The user should accept conditions at:
    # - https://huggingface.co/ai4bharat/indicwav2vec-hindi
    # - https://huggingface.co/ai4bharat/indicwav2vec_v1_gujarati
    print("[!] IMPORTANT: The Hindi and Gujarati Speech models from 'ai4bharat' are GATED.")
    print("    Before downloading, please make sure:")
    print("    1. You have a Hugging Face account (https://huggingface.co).")
    print("    2. You visited their pages and accepted terms:")
    print("       - https://huggingface.co/ai4bharat/indicwav2vec-hindi")
    print("       - https://huggingface.co/ai4bharat/indicwav2vec_v1_gujarati")
    print("    3. You logged in locally using: huggingface-cli login")
    print("       (or set the HF_TOKEN environment variable)")
    print("-" * 70)
    
    confirm = input("Are you ready to begin downloading? (y/n) [y]: ").strip().lower()
    if confirm not in ('', 'y', 'yes'):
        print("[*] Aborted. Run this script again when you are ready.")
        sys.exit(0)

    # Define model configurations
    models_dir = Path(__file__).resolve().parent / "Models"
    models_dir.mkdir(parents=True, exist_ok=True)

    models = {
        "LaBSE (Embedding Model)": {
            "repo_id": "sentence-transformers/LaBSE",
            "local_dir": models_dir / "LaBSE",
            "ignore_patterns": ["*.h5", "*.ot", "*.msgpack", "rust_model.ot"]
        },
        "Whisper Large V3 Turbo (English Speech-to-Text)": {
            "repo_id": "openai/whisper-large-v3-turbo",
            "local_dir": models_dir / "whisper_large_v3_turbo",
            "ignore_patterns": ["*.h5", "*.ot", "*.msgpack", "rust_model.ot", "*.flac"]
        },
        "IndicWav2Vec Hindi (Hindi Speech-to-Text)": {
            "repo_id": "ai4bharat/indicwav2vec-hindi",
            "local_dir": models_dir / "indicwav2vec_hindi",
            "ignore_patterns": ["*.h5", "*.ot", "*.msgpack", "rust_model.ot"]
        },
        "IndicWav2Vec Gujarati (Gujarati Speech-to-Text)": {
            "repo_id": "ai4bharat/indicwav2vec_v1_gujarati",
            "local_dir": models_dir / "indicwav2vec_v1_gujarati",
            "ignore_patterns": ["*.h5", "*.ot", "*.msgpack", "rust_model.ot"]
        }
    }

    print("\n[+] Models will be saved to:", models_dir)
    print("-" * 70)

    for display_name, config in models.items():
        repo_id = config["repo_id"]
        local_path = config["local_dir"]
        
        print(f"\n[+] Preparing to download {display_name}...")
        print(f"    Source: https://huggingface.co/{repo_id}")
        print(f"    Destination: {local_path}")
        
        if local_path.is_dir() and any(local_path.iterdir()):
            print(f"    [*] Target folder already exists and is not empty.")
            skip = input(f"    Do you want to skip downloading {display_name}? (y/n) [y]: ").strip().lower()
            if skip in ('', 'y', 'yes'):
                print(f"    [->] Skipped {display_name}.")
                continue

        try:
            print(f"    [*] Fetching and downloading files (this might take several minutes)...")
            snapshot_download(
                repo_id=repo_id,
                local_dir=local_path,
                local_dir_use_symlinks=False,
                ignore_patterns=config["ignore_patterns"],
                max_workers=4
            )
            print(f"    [+] Successfully downloaded {display_name}!")
        except Exception as e:
            print(f"    [-] Error downloading {display_name}:")
            print(f"        {e}")
            print(f"    [-] If this is a gated model, make sure you ran 'huggingface-cli login'.")
            
            # Offer option to skip/continue
            choice = input("\n    Do you want to continue with other models? (y/n) [y]: ").strip().lower()
            if choice not in ('', 'y', 'yes'):
                print("[-] Download process halted by user.")
                sys.exit(1)

    print("\n" + "=" * 70)
    print("🎉 All model download processes completed!")
    print("=" * 70)
    print("Next steps:")
    print("1. Ensure Ollama is running and has gemma3:4b pulled (ollama pull gemma3:4b)")
    print("2. Ensure Tesseract OCR is installed on your machine with Hindi and Gujarati assets.")
    print("3. Run the application: python app.py")
    print("=" * 70)

if __name__ == "__main__":
    main()
