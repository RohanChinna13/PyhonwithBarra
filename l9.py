files = ['report.csv', 'data.json', 'image.png', 'script.py', 'report.csv']

for file in files:
    if files.count(file) > 1:
        print(f"Duplicate file found: {file}")
        break
else:
    print("No duplicate files found.")