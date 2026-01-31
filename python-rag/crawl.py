import requests
from bs4 import BeautifulSoup

urls = [
    "https://www.nerdfitness.com/blog/how-to-build-your-own-workout-routine/",
    "https://www.nerdfitness.com/blog/healthy-eating/",
    "https://www.nerdfitness.com/blog/the-7-best-at-home-workout-routines-the-ultimate-guide-for-training-without-a-gym/",
    "https://www.nerdfitness.com/blog/beginner-body-weight-workout-burn-fat-build-muscle/",
    "https://www.nerdfitness.com/blog/the-20-minute-beginner-kettlebell-workout-build-muscle-and-burn-fat/"
]

headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

output_file = "data.txt"

def clean_text(html):
    soup = BeautifulSoup(html, "html.parser")

    for tag in soup(["script", "style", "noscript"]):
        tag.extract()

    text = soup.get_text(separator="\n")
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    return "\n".join(lines)

def main():
    with open(output_file, "w", encoding="utf-8") as f:
        for url in urls:
            print(f"Fetching: {url}")
            res = requests.get(url, headers=headers, timeout=10)

            if res.status_code == 200:
                page_text = clean_text(res.text)
                f.write(f"\n\n===== URL: {url} =====\n\n")
                f.write(page_text)
                print("Success ✅")
            else:
                print(f"Failed with status: {res.status_code}")

    print(f"\nAll pages saved to {output_file}")

if __name__ == "__main__":
    main()
