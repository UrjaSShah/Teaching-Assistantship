import zipfile
from bs4 import BeautifulSoup
import pandas as pd
import os
import argparse

def main():
    parser = argparse.ArgumentParser(description="Extract student questions from HTML files inside a ZIP and save to Excel")
    parser.add_argument("zip_path", help="Path to the .zip file")
    parser.add_argument("submissionid", help="Submission ID to be used in the output filename")
    args = parser.parse_args()

    zip_path = args.zip_path
    submission_id = args.submissionid
    output_excel = f"StudentQuestions_{submission_id}.xlsx"

    data = []

    with zipfile.ZipFile(zip_path, 'r') as z:
        for file_name in z.namelist():
            if file_name.endswith(".html"):
                with z.open(file_name) as f:
                    html_content = f.read().decode("utf-8", errors="ignore")
                    soup = BeautifulSoup(html_content, "html.parser")

                    # Extract student name (after the colon in <title>)
                    title_text = soup.title.string if soup.title else ""
                    student_name = title_text.split(":", 1)[1].strip() if ":" in title_text else title_text.strip()

                    # Extract the question text inside <div>
                    question_div = soup.find("div")
                    question = question_div.get_text(strip=True) if question_div else ""

                    data.append({
                        "student_name": student_name,
                        "question": question
                    })

    df = pd.DataFrame(data)
    df.to_excel(output_excel, index=False)

    print(f"✅ Extracted {len(data)} questions and saved to {output_excel}")

if __name__ == "__main__":
    main()

