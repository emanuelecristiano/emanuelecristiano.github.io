import os
import re
from scholarly import scholarly

SCHOLAR_ID = "k96fucoAAAAJ"
BIB_FILE = "_bibliography/papers.bib"

def clean_key(author, year, title):
    first_author = author.split(" and ")[0].split()[-1].lower()
    first_author = re.sub(r"[^a-z]", "", first_author) or "cristiano"
    first_word = re.sub(r"[^a-z]", "", title.split()[0].lower()) if title else "paper"
    return f"{first_author}{year}{first_word}"

def main():
    if os.path.exists(BIB_FILE):
        with open(BIB_FILE, "r", encoding="utf-8") as f:
            existing_bib = f.read()
    else:
        existing_bib = ""

    # Se c'è ancora l'articolo di esempio di Einstein, lo rimuove
    if "einstein1935can" in existing_bib:
        existing_bib = ""

    existing_lower = existing_bib.lower()

    author = scholarly.search_author_id(SCHOLAR_ID)
    author = scholarly.fill(author, sections=["publications"])

    new_entries = []
    for pub in author.get("publications", []):
        pub_id = pub.get("author_pub_id", "")
        title = pub.get("bib", {}).get("title", "").strip()

        # Salta se già presente per ID Scholar o per titolo
        if pub_id and pub_id.lower() in existing_lower:
            continue
        if title and title.lower() in existing_lower:
            continue

        filled = scholarly.fill(pub)
        bib = filled.get("bib", {})
        title = bib.get("title", "Untitled").strip()
        authors = bib.get("author", "Emanuele Cristiano").strip()
        year = str(bib.get("pub_year", "2026")).strip()
        venue = bib.get("journal") or bib.get("venue") or bib.get("booktitle") or ""
        abstract = bib.get("abstract", "").replace("{", "").replace("}", "").strip()
        pub_url = filled.get("pub_url", "")

        key = clean_key(authors, year, title)
        entry_type = "article" if bib.get("journal") else "inproceedings" if bib.get("booktitle") else "misc"

        lines = [
            f"@{entry_type}{{{key},",
            f"  title = {{{title}}},",
            f"  author = {{{authors}}},",
            f"  year = {{{year}}},",
        ]
        if venue:
            field = "journal" if entry_type == "article" else "booktitle"
            lines.append(f"  {field} = {{{venue}}},")
        if abstract:
            lines.append(f"  abstract = {{{abstract}}},")
        if pub_url:
            lines.append(f"  html = {{{pub_url}}},")
        if pub_id:
            lines.append(f"  google_scholar_id = {{{pub_id.split(':')[-1]}}},")
        lines.append("  bibtex_show = {true},")
        lines.append("  selected = {true}")
        lines.append("}\n")

        new_entries.append("\n".join(lines))

    if new_entries:
        with open(BIB_FILE, "w", encoding="utf-8") as f:
            updated = (existing_bib.rstrip() + "\n\n" + "\n".join(new_entries)).strip() + "\n"
            f.write(updated)
        print(f"Aggiunte {len(new_entries)} nuove pubblicazioni.")
    else:
        print("Nessuna nuova pubblicazione trovata.")

if __name__ == "__main__":
    main()
