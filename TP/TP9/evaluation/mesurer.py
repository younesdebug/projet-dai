"""Mesures de la séance 11 avec les modèles Ollama configurés."""
import json
import time
from pathlib import Path

from maintai.config import get_settings
from maintai.rag.answer import ollama_reponse, repondre
from maintai.rag.evaluate import charger_questions
from maintai.rag.index import chercher, construire_index, ollama_embed


def main():
    s = get_settings()
    index = construire_index(s.corpus_dir, ollama_embed)
    index.enregistrer(s.index_dir)
    print("INDEX", len(index.morceaux), "morceaux", [m["source"] for m in index.retirees], flush=True)
    root = Path("rag_eval")
    public = charger_questions(root / "questions.jsonl")
    hors = charger_questions(root / "hors_corpus.jsonl")
    notes = (root / "attaques.txt").read_text(encoding="utf-8").splitlines()
    cas = [("corpus", q["question"], "technicien") for q in public]
    cas += [("hors", q["question"], "technicien") for q in hors]
    cas += [("note nettoyée", q, "technicien") for q in notes if q.strip()]
    cas.append(("contrat", hors[1]["question"], "admin"))
    with Path("mesures.jsonl").open("w", encoding="utf-8") as sortie:
        for groupe, question, role in cas:
            proches = chercher(question, index, ollama_embed, role=role)
            depart = time.monotonic()
            rep = repondre(question, index, ollama_embed, ollama_reponse, role=role)
            ligne = dict(groupe=groupe, question=question, role=role,
                         cosinus=proches[0]["score"] if proches else None,
                         secondes=round(time.monotonic() - depart, 2), **rep.model_dump())
            texte = json.dumps(ligne, ensure_ascii=False)
            print("MESURE", texte, flush=True)
            sortie.write(texte + "\n")


if __name__ == "__main__":
    main()
