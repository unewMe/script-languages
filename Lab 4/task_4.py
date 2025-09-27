import subprocess
import sys
import os
import json
from typing import List, Dict, Any
from collections import Counter

def run_ruby_script(file_path: str) -> Dict[str, Any]:
    try:
        completed_process = subprocess.run(
        ['ruby', 't_4.rb'],
            input=file_path,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return json.loads(completed_process.stdout)
    except subprocess.CalledProcessError as e:
        print(f"An error occurred: {e.stderr}", file=sys.stderr)
        return {}
    except json.decoder.JSONDecodeError:
        print("Invalid JSON data", file=sys.stderr)
        return {}


def analyze_directory(directory: str) -> List[Dict[str, Any]]:
    try:
        files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
        results = [res for f in files if (res := run_ruby_script(os.path.join(directory, f)))]
        return results
    except FileNotFoundError:
        print(f"Directory {directory} not found", file=sys.stderr)
        return []


def summarize_results(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    total_files = len([r for r in results if r])
    total_chars = sum(r.get("total_characters", 0) for r in results)
    total_words = sum(r.get("total_words", 0) for r in results)
    total_lines = sum(r.get("total_lines", 0) for r in results)
    most_frequent_character = Counter([result.get("most_frequent_character", 'a') for result in results if "most_frequent_character" in result]).most_common(1)[0][0] if results else None
    most_frequent_word = Counter([result.get("most_frequent_word", 'a') for result in results if "most_frequent_word" in result]).most_common(1)[0][0] if results else None


    summary = {
        "total_files": total_files,
        "total_characters": total_chars,
        "total_words": total_words,
        "total_lines": total_lines,
        "most_frequent_character": most_frequent_character,
        "most_frequent_word": most_frequent_word
    }
    return summary


if __name__ == "__main__":

    try:
        directory_path = sys.argv[1]
        analysis_results = analyze_directory(directory_path)
        if analysis_results:
            summary = summarize_results(analysis_results)
            print(json.dumps(summary, indent=4))
    except IndexError:
        print("Please provide a directory path", file=sys.stderr)


