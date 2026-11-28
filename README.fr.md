# Strategy Radar

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Deutsch](README.de.md) · **Français**

> Transformer « dans quel secteur entrer ? » en trois chiffres vérifiables : un score de hype, la position dans le pool de profits, une distribution de revenus.

La plupart des conseils de carrière offrent l'une de deux choses : des banalités correctes, ou la chance de quelqu'un d'autre. Ce dépôt propose une troisième voie : **réfuter d'abord le hype, localiser ensuite où l'argent reste réellement, modéliser les revenus, puis écrire un plan de 90 jours.** Deux de ces étapes sont du code exécutable ; les deux autres sont des modèles dont les questions sont déjà rédigées.

## Ce que cela remplace

| Ce qu'on reçoit d'habitude | Pourquoi cela ne sert à rien |
|---|---|
| « L'IA a un grand avenir » | Exact, non falsifiable, inutile pour décider |
| « J'ai réussi, tu peux réussir » | Biais de survie avec un échantillon de taille un |
| Un rapport sectoriel de 40 pages | Se termine par « le marché atteindra X milliards en 2030 » |

Strategy Radar remplace les trois par un processus qui produit un **classement** et **les conditions dans lesquelles ce classement est faux**.

## Démarrage rapide

```bash
git clone https://github.com/beiduqichonghua/strategy-radar.git
cd strategy-radar

# 1) Noter un secteur (cinq critères, 0–2 chacun)
python scripts/hype_score.py --name "batterie solide" \
  --penetration 1 --unit-econ 1 --capex 2 --util 1 --orders 1

# 2) Modéliser une trajectoire de revenus (sans dépendances)
python scripts/income_model.py --preset quant_us,bigtech,academia --years 20

# 3) Avec vos propres paramètres
pip install -r scripts/requirements.txt
python scripts/income_model.py --profile assets/profile.example.yaml --out out/
```

## Installer comme Agent Skill

Le dépôt suit la convention **Agent Skills** (`SKILL.md` + frontmatter YAML) : tout client compatible peut le charger.

| Environnement | Comment |
|---|---|
| **DeepSeek Harness / DSH** | copier le dossier dans le répertoire des skills, p. ex. `resources/runtime/office-skills/strategy-radar/` |
| **Claude Code / clients compatibles** | `cp -r strategy-radar ~/.claude/skills/strategy-radar` |
| **N'importe quel chat LLM** | coller `SKILL.md` dans le prompt système ; coller un fichier `references/*.md` seulement s'il est cité |

Détails dans [INSTALL.md](INSTALL.md).

## Contenu

```
strategy-radar/
├─ SKILL.md                  entrée : deux modes, cinq principes, règles de sortie
├─ references/               11 manuels de méthodologie
│  ├─ 00-method-map.md       sept types d'institutions, comparaison en huit axes
│  ├─ 01-consulting.md       McKinsey 7 étapes / BCG / Bain / Big Four
│  ├─ 02-geopolitics.md      Eurasia / jeux de guerre / indice GPR / sanctions
│  ├─ 03-macro.md            la machine Bridgewater / IMF-BIS-Fed / réflexivité
│  ├─ 04-buyside-sellside.md CMA buy-side / PIMCO / Goldman / CICC en six parties
│  ├─ 05-industry-frameworks.md cinq forces / courbe S / offre-demande / courbe de coûts
│  ├─ 06-quant.md            généalogie des facteurs / pipeline alpha / boîte anti-surajustement
│  ├─ 07-math-translation.md méthodologie → objet mathématique, un tableau
│  ├─ 08-hype-filter.md      cinq indicateurs de hype + quatre leçons historiques
│  ├─ 09-value-pool.md       analyse du pool de profits + logique du vendeur de pelles
│  └─ 10-income-model.md     identité du revenu, sept trajectoires, coût d'un doctorat
├─ workflows/                quatre workflows exécutables
├─ assets/                   schéma de profil, YAML d'exemple, scorecard, modèle de rapport
├─ scripts/                  income_model.py, hype_score.py
└─ tools/                    push_to_github.py (API REST, sans gh CLI)
```

## Cinq principes

1. **Toute analyse est de l'information compressée en distribution de probabilité.** Une estimation ponctuelle sans incertitude n'est pas une analyse.
2. **La valeur d'un jugement est proportionnelle à sa distance au P&L.** Rapport → recommandation → position → propriété : un ordre de grandeur par palier.
3. **Reproductible → scalable.** Ce qui ne l'est pas doit être étiqueté « jugement d'expert ».
4. **Le pool de profits n'est pas en bout de chaîne.** Les intrants irremplaçables captent l'essentiel de la marge ; les marques grand public souvent le moins.
5. **Revenu ≈ marge brute du secteur × rareté du poste × distance au P&L × propriété.** Les quatre se changent, mais l'ordre compte.

## Les deux briques exécutables

**Filtre de hype.** Cinq critères notés de 0 à 2. Si le critère commandes/FID est nul, le total est plafonné à 5 sur 10 : les quatre premiers se laissent contaminer par le récit, un contrat signé non.

**Modèle de revenus.** Courbe de saturation plus cumul actualisé :

```
y(t) = start + (cap - start)(1 - e^(-t/tau)) + drift * t
cum  = sum( y(t) / (1 + r)^t )
E    = survival * P50 + (1 - survival) * fallback
```

Il rapporte toujours trois chiffres : la médiane à l'année 10, le P10 (où l'on atterrit en cas d'échec) et le cumul actualisé sur 20 ans (le coût d'opportunité). Ne donner que la médiane, c'est se mentir.

## Avertissement sur les données

Tous les chiffres de salaire, de taille de marché et de valorisation sont des **estimations d'ordre de grandeur 2025–2026**, issues d'offres publiques, d'autodéclarations de candidats (levels.fyi / WSO), de la presse et de fourchettes de chasseurs de têtes. Ce ne sont ni des prévisions, ni des conseils d'investissement, ni des garanties de rémunération. Les médianes réelles sont souvent inférieures à ce qu'on lit en ligne, car la déclaration elle-même souffre d'un biais de survie. Remplacez les paramètres par les vôtres avant de conclure.

## Licence

MIT. Voir [LICENSE](LICENSE).
