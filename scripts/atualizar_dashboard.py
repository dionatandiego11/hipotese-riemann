"""Regenera o painel local DASHBOARD.html sem ler dados experimentais ou executar análises."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def extract_title_and_excerpt(text: str, stem: str) -> tuple[str, str]:
    title_match = re.search(r"^#\s+(.+)", text, re.M)
    title = title_match.group(1).strip() if title_match else stem
    lines = []
    for raw in text.splitlines():
        s = raw.strip()
        if not s:
            if lines:
                break
            continue
        if s.startswith(("#", "---", "|", "```", "$$")):
            continue
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        s = re.sub(r"[*_`>]", "", s).strip()
        if s:
            lines.append(s)
        if sum(len(x) for x in lines) >= 180:
            break
    excerpt = " ".join(lines)[:200].strip()
    if len(" ".join(lines)) > 200:
        excerpt = excerpt.rsplit(" ", 1)[0] + "…"
    return title, excerpt


def extract_date(rel_path: str, text: str) -> str:
    m_path = re.search(r"(2026)(\d{2})(\d{2})", rel_path)
    if m_path:
        return f"{m_path.group(3)}/{m_path.group(2)}/{m_path.group(1)}"
    m_text = re.search(r"\b(\d{2}/\d{2}/2026)\b", text[:600])
    if m_text:
        return m_text.group(1)
    return "—"


def extract_tags(rel_path: str, title: str) -> list[str]:
    low = f"{rel_path} {title}".lower()
    tags = []
    if "errata" in low or "revisao" in low or "retirada" in low:
        tags.append("errata")
    if "declaracao" in low or "protocolo" in low or "adendo" in low:
        tags.append("protocolo")
    if "auditoria" in low or "leitura" in low or "adriazola" in low or "alpoge" in low or "openai" in low or "qrh" in low:
        tags.append("auditoria")
    if "collatz" in low or "syracuse" in low or "weil" in low or "semente" in low or "reescrita" in low or "disponibilidade" in low or "complementaridade" in low or "politica_inversa" in low:
        tags.append("collatz")
    if "riemann" in low or "zeta" in low or "dirichlet" in low or "maass" in low or "momentos" in low or "variancia" in low or "razoes" in low or "m4" in low or "pico" in low or "espectro" in low:
        tags.append("riemann")
    if "hamilton" in low or "operador" in low or "etapa11" in low or "bbm" in low or "sierra" in low or "nucleo" in low or "resolvente" in low or "gram" in low:
        tags.append("operadores")
    if not tags:
        tags.append("geral")
    return tags


def collect_documents() -> list[dict]:
    paths: list[tuple[str, Path]] = []
    for p in sorted(ROOT.glob("*.md")):
        paths.append(("raiz", p))
    for folder in ("docs", "teorias", "hipoteses", "biblioteca", "pesquisa", "organizacao"):
        for p in sorted((ROOT / folder).rglob("*.md")):
            paths.append((folder, p))
    results_dir = ROOT / "results"
    if results_dir.is_dir():
        for p in sorted(results_dir.rglob("*.md")):
            rel_parts = p.relative_to(results_dir).parts
            if rel_parts and rel_parts[0].startswith("run_"):
                continue
            if len(rel_parts) > 3:
                continue
            paths.append(("results", p))

    docs = []
    seen = set()
    for folder, path in paths:
        rel = path.relative_to(ROOT).as_posix()
        if rel in seen:
            continue
        seen.add(rel)
        text = path.read_text(errors="replace")
        title, excerpt = extract_title_and_excerpt(text, path.stem)
        docs.append({
            "path": rel,
            "title": title,
            "folder": folder,
            "date": extract_date(rel, text),
            "excerpt": excerpt,
            "tags": extract_tags(rel, title),
        })
    return docs


def main() -> None:
    data = json.loads((ROOT / "dashboard/estudos.json").read_text(encoding="utf-8"))
    docs = collect_documents()

    missing = 0
    for node in data["nodes"]:
        node["source_exists"] = (ROOT / node["file"]).is_file()
        if not node["source_exists"]:
            missing += 1
        for ef in node.get("extra_files", []):
            ef["exists"] = (ROOT / ef["path"]).is_file()
            if not ef["exists"]:
                missing += 1

    for disc in data.get("discrepancies", []):
        disc["summary_exists"] = (ROOT / disc["summary_file"]).is_file()
        disc["note_exists"] = (ROOT / disc["note_file"]).is_file()
        if not disc["summary_exists"] or not disc["note_exists"]:
            missing += 1

    test_count = len(list((ROOT / "tests").glob("test_*.py"))) if (ROOT / "tests").is_dir() else 0
    src_mods = len(list((ROOT / "src/riemann_spectra").glob("*.py"))) if (ROOT / "src/riemann_spectra").is_dir() else 0
    collatz_mods = len(list((ROOT / "collatz").glob("*.py"))) if (ROOT / "collatz").is_dir() else 0
    result_dirs = len([d for d in (ROOT / "results").iterdir() if d.is_dir()]) if (ROOT / "results").is_dir() else 0

    data["documents"] = docs
    data["inventory"] = {
        "nodes": len(data["nodes"]),
        "edges": len(data["edges"]),
        "discrepancies": len(data.get("discrepancies", [])),
        "documents": len(docs),
        "tests": test_count,
        "modules": src_mods + collatz_mods,
        "result_dirs": result_dirs,
    }
    data["snapshot"] = data.get("meta", {}).get("snapshot", "28/11/2026")

    serialized = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    template = (ROOT / "dashboard/template.html").read_text(encoding="utf-8")
    (ROOT / "DASHBOARD.html").write_text(template.replace("__PROJECT_DATA__", serialized), encoding="utf-8")
    print(
        f"Dashboard atualizado: {len(data['nodes'])} estudos, {len(data.get('discrepancies', []))} divergências, "
        f"{len(docs)} documentos, {result_dirs} pastas em results/. Fontes ausentes: {missing}."
    )


if __name__ == "__main__":
    main()
