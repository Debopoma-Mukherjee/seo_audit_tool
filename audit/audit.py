import requests
from bs4 import BeautifulSoup

def seo_audit(url):
    report = {
        "title": None,
        "title_length": 0,
        "title_status": None,
        "title_suggestion": None,

        "meta_description": None,
        "meta_length": 0,
        "meta_status": None,
        "meta_suggestion": None,

        "h1_tags": [],
        "h1_status": None,
        "h1_suggestion": None,

        "images_without_alt": 0,
        "images_status": None,
        "images_suggestion": None,

        "error": None
    }

    try:
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")

        # ---- Title ----
        title = soup.title.string.strip() if soup.title and soup.title.string else None
        report["title"] = title
        report["title_length"] = len(title) if title else 0

        if not title:
            report["title_status"] = "⚠️ Title Missing (0/50)"
            report["title_suggestion"] = "<title>Your page title here (50–60 characters)</title>"
        elif len(title) < 50:
            report["title_status"] = f"⚠️ Too short: {len(title)}/50 (can add more)"
            report["title_suggestion"] = "Add more relevant keywords to reach 50–60 characters."
        elif 50 <= len(title) <= 60:
            report["title_status"] = f"Optimal length: {len(title)}/50-60"
        else:
            report["title_status"] = f"⚠️ Too long: {len(title)}/60 (should reduce)"
            report["title_suggestion"] = "Shorten the title to stay within 60 characters."

        # ---- Meta Description ----
        desc = soup.find("meta", attrs={"name": "description"})
        meta = desc["content"].strip() if desc and desc.get("content") else None
        report["meta_description"] = meta
        report["meta_length"] = len(meta) if meta else 0

        if not meta:
            report["meta_status"] = "⚠️ Meta Description Missing (0/150)"
            report["meta_suggestion"] = '<meta name="description" content="Write a summary of your page (150–160 characters).">'
        elif len(meta) < 150:
            report["meta_status"] = f"⚠️ Too short: {len(meta)}/150 (can add more)"
            report["meta_suggestion"] = "Add more descriptive keywords to reach 150–160 characters."
        elif 150 <= len(meta) <= 160:
            report["meta_status"] = f"Optimal length: {len(meta)}/150-160"
        else:
            report["meta_status"] = f"⚠️ Too long: {len(meta)}/160 (should reduce)"
            report["meta_suggestion"] = "Trim your description to stay within 160 characters."

        # ---- H1 Tags ----
        h1_tags = [h1.get_text(strip=True) for h1 in soup.find_all("h1")]
        report["h1_tags"] = h1_tags
        count_h1 = len(h1_tags)

        if count_h1 == 0:
            report["h1_status"] = " ⚠️No H1 tag found (0/1)"
            report["h1_suggestion"] = "<h1>Your main page heading here</h1>"
        elif count_h1 == 1:
            report["h1_status"] = "Correct: Exactly 1 H1 tag (1/1)"
        else:
            report["h1_status"] = f"⚠️ {count_h1} H1 tags found (should be 1)"
            report["h1_suggestion"] = "Keep only one <h1> and use <h2>, <h3> for subheadings."

        # ---- Images ----
        images = soup.find_all("img")
        total_images = len(images)
        missing_alts = sum(1 for img in images if not img.get("alt"))
        report["images_without_alt"] = missing_alts

        if total_images == 0:
            report["images_status"] = "⚠️ No images found"
        elif missing_alts == 0:
            report["images_status"] = f"All {total_images} images have alt attributes ({total_images}/{total_images})"
        else:
            report["images_status"] = f"⚠️ {missing_alts}/{total_images} images missing alt attributes"
            report["images_suggestion"] = '<img src="image.jpg" alt="Describe the image here">'

    except Exception as e:
        report["error"] = str(e)

    return report
