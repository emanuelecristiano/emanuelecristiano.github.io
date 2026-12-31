import os
import re
import urllib.request
import json

ORCID_ID = "0009-0000-1360-8179"
BIB_FILE = "_bibliography/papers.bib"

def get_orcid_works(orcid_id):
    url = f"https://orcid.org{orcid_id}/works"
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode("utf-8"))

def get_work_detail(orcid_id, put_code):
    url = f"https://orcid.org{orcid_id}/work/{put_code}"
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode("utf-8"))

def main():
    if os.path.exists(BIB_FILE):
        with open(BIB_FILE, "r", encoding="utf-8") as f:
            existing_bib = f.read()
    else:
        existing_bib = ""

    # Rimuove le pubblicazioni segnaposto di Einstein del template
    if "einstein1935can" in existing_bib or "einstein1950meaning" in existing_bib:
        existing_bib = ""

    existing_lower = existing_bib.lower()
    works_data = get_orcid_works(ORCID_ID)

    new_entries = []
    for group in works_data.get("group", []):
        summaries = group.get("work-summary", [])
        if not summaries:
            continue
        summary = summaries[0]
        put_code = summary.get("put-code")
        title = summary.get("title", {}).get("title", {}).get("value", "").strip()

        if not title or title.lower() in existing_lower:
            continue

        detail = get_work_detail(ORCID_ID, put_code)
        citation = detail.get("citation") or {}
        bib_value = citation.get("citation-value", "") if citation.get("citation-type") == "bibtex" else ""

        if bib_value:
            # Aggiunge i campi visivi di al-folio al BibTeX ufficiale di ORCID
            if "bibtex_show" not in bib_value:
                bib_value = re.sub(r"\}\s*$", ",\n  bibtex_show = {true},\n  selected = {true}\n}", bib_value.strip())
            new_entries.append(bib_value)
        else:
            # Costruisce la voce BibTeX dai metadati ORCID se il BibTeX grezzo non è presente
            year = (summary.get("publication-date") or {}).get("year", {}).get("value", "2026")
            journal = (summary.get("journal-title") or {}).get("value", "")
            doi = ""
            for ext in (summary.get("external-ids") or {}).get("external-id", []):
                if ext.get("external-id-type") == "doi":
                    doi = ext.get("external-id-value", "")
                    break
            first_word = re.sub(r"[^a-z]", "", title.split()[0].lower()) or "work"
            key = f"cristiano{year}{first_word}{put_code}"
            lines = [
                f"@article{{{key},",
                f"  title = {{{title}}},",
                f"  author = {{Cristiano, Emanuele}},",
                f"  year = {{{year}}},",
            ]
            if journal:
                lines.append(f"  journal = {{{journal}}},")
            if doi:
                lines.append(f"  doi = {{{doi}}},")
            lines.append("  bibtex_show = {true},")
            lines.append("  selected = {true}")
            lines.append("}")
            new_entries.append("\n".join(lines))

    if new_entries:
        with open(BIB_FILE, "w", encoding="utf-8") as f:
            updated = (existing_bib.rstrip() + "\n\n" + "\n\n".join(new_entries)).strip() + "\n"
            f.write(updated)
        print(f"Aggiunte {len(new_entries)} pubblicazioni da ORCID.")
    else:
        print("Nessuna nuova pubblicazione trovata su ORCID.")

if __name__ == "__main__":
    main()
