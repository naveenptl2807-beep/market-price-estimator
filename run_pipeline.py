import subprocess

print("Starting Market AI Pipeline...\n")

print("1. Downloading stock data...")
subprocess.run(["python", "scripts/data_download.py"])

print("\n2. Creating indicators...")
subprocess.run(["python", "scripts/create_features.py"])

print("\n3. Training model...")
subprocess.run(["python", "scripts/train_model.py"])

print("\n4. Predicting next price...")
subprocess.run(["python", "scripts/predict_price.py"])

print("\nPipeline finished!")