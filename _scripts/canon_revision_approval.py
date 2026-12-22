#!/usr/bin/env python3
"""canon_revision_approval — reçu d'approbation de l'owner pour une révision renvoyée (P54 (c)).

P54 (journal des principes du monorepo) renvoie à l'owner, au lieu de les valider
automatiquement, les révisions d'une fiche promue qui portent un désaccord entre l'auteur et le
relecteur, une affirmation de sécurité, un chiffre sans deux sources ou un changement d'identité.
Ce script prépare le reçu qui lève ce renvoi pour UNE révision exacte : type, règle, fiche,
empreintes de la proposition et du canon remplacé, cas renvoyés. Il réutilise la primitive de
signature de l'activation des sources (activation_receipt.py : ssh-keygen, clé de confiance
lue au commit HEAD dans _meta/source-activation-trust.json), dans un espace de noms distinct.

  --print          affiche la charge à signer, n'écrit rien (aucune clé).
  --key CHEMIN     signe avec la clé de l'owner (geste réservé à l'owner, sur sa machine) et
                   dépose le reçu sous _audit/canon-revision-approvals/<slug>/.

Le script ne décide rien : le décideur relit le reçu, vérifie la signature et l'empreinte de la
révision ; une proposition ou un canon modifié après la signature rend le reçu inopérant.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import activation_receipt  # noqa: E402
import promotion_decision as dec  # noqa: E402


def approval_payload(target, wiki_root, raw_root=None) -> dict:
    """Charge du reçu pour la révision `target`, telle que le décideur l'attend. Lève si la
    proposition ne déclare pas de révision ou n'a aucun cas de renvoi."""
    decision = dec.canonical_promotion_decision(Path(target), Path(wiki_root), raw_root=raw_root)
    trace = decision.get("canon_revision")
    if not isinstance(trace, dict) or trace.get("evaluated") is not True:
        raise ValueError("aucune révision déclarée évaluée pour cette proposition")
    referral = trace.get("owner_referral") or {}
    cases = list(referral.get("cases") or [])
    expected = (referral.get("approval") or {}).get("expected")
    if not cases or not isinstance(expected, dict):
        raise ValueError("aucun cas de renvoi à l'owner pour cette révision")
    return {**expected, "cases": cases}


def receipt_path(wiki_root, payload) -> Path:
    digest = hashlib.sha256(activation_receipt.canonical(payload)).hexdigest()
    return (Path(wiki_root) / dec.CANON_REVISION_APPROVALS_DIR
            / dec._approval_slug(payload["slug"]) / f"{digest}.json")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--target", required=True)
    parser.add_argument("--wiki-root", default=".")
    parser.add_argument("--raw-root", default=None)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--print", action="store_true", dest="print_only")
    mode.add_argument("--key")
    args = parser.parse_args(argv)
    payload = approval_payload(args.target, args.wiki_root, args.raw_root)
    if args.print_only:
        print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))
        return 0
    receipt = activation_receipt.sign_payload(payload, args.key,
                                              namespace=dec.CANON_REVISION_APPROVAL_NAMESPACE)
    path = receipt_path(args.wiki_root, payload)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(receipt, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8")
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
