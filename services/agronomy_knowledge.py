"""
AgriFusion Sentinel — Agronomy Knowledge & Diagnostic Treatment Engine.
Provides comprehensive pathogen profiles, cultural controls, biological solutions,
and targeted chemical treatments for crop health decision support.
"""

from typing import Dict, Any

DISEASE_DB: Dict[str, Dict[str, Any]] = {
    # Apple diseases
    "Apple__apple_scab": {
        "crop": "Apple",
        "condition": "Apple Scab",
        "pathogen_type": "Fungal (Venturia inaequalis)",
        "severity": "Moderate to High",
        "symptoms": "Olive-green to velvety brown lesions on leaves and fruit, causing foliage distortion and premature drop.",
        "cultural_actions": "Rake and destroy fallen leaves in autumn to eliminate overwintering spores; prune canopies to promote rapid drying.",
        "organic_remedies": "Apply sulfur or copper octanoate sprays early in bud-break; use Bio-fungicides like Bacillus subtilis.",
        "chemical_treatments": "Myclobutanil, Mancozeb, or Captan applied preventively from green-tip stage through petal fall.",
        "prevention": "Plant resistant cultivars (e.g., Enterprise, Liberty, GoldRush); avoid overhead irrigation."
    },
    "Apple__black_rot": {
        "crop": "Apple",
        "condition": "Black Rot",
        "pathogen_type": "Fungal (Botryosphaeria obtusa)",
        "severity": "High",
        "symptoms": "Frogeye leaf spots with purple margins and pale centers; necrotic fruit rot with concentric rings.",
        "cultural_actions": "Prune out diseased twigs and remove all mummified apples from the orchard tree and ground.",
        "organic_remedies": "Copper fungicides applied during dormancy; sulfur-based sprays during early vegetative phases.",
        "chemical_treatments": "Thiophanate-methyl, Captan, or Strobilurin (e.g., Pyraclostrobin) based fungicides.",
        "prevention": "Ensure wounds from pruning are clean; manage insect damage that creates spore entry points."
    },
    "Apple__cedar_apple_rust": {
        "crop": "Apple",
        "condition": "Cedar Apple Rust",
        "pathogen_type": "Fungal (Gymnosporangium juniperi-virginianae)",
        "severity": "Moderate",
        "symptoms": "Bright yellow-orange spots on upper leaf surfaces that develop tube-like structures (aecia) underneath.",
        "cultural_actions": "Eradicate nearby wild Eastern Redcedar or Juniper trees within 1–2 miles where practical; prune galls from ornamentals.",
        "organic_remedies": "Liquid sulfur or Serenade (Bacillus subtilis) sprays every 7–10 days during spring sporulation.",
        "chemical_treatments": "Myclobutanil or Propiconazole applied between pink bud stage and petal fall.",
        "prevention": "Choose rust-resistant cultivars (e.g., Redfree, Priscilla, Freedom)."
    },

    # Corn / Maize
    "Corn__common_rust": {
        "crop": "Corn (Maize)",
        "condition": "Common Rust",
        "pathogen_type": "Fungal (Puccinia sorghi)",
        "severity": "Moderate",
        "symptoms": "Golden-brown to cinnamon-brown pustules scattered across both upper and lower leaf surfaces.",
        "cultural_actions": "Rotate fields to non-grass crops; shred crop residue post-harvest to reduce local micro-reservoirs.",
        "organic_remedies": "Bacillus amyloliquefaciens or sulfur dusting during early vegetative stages.",
        "chemical_treatments": "Azoxystrobin + Difenoconazole or Pyraclostrobin + Fluxapyroxad when 50% of plants show pustules.",
        "prevention": "Plant hybrids with high specific or partial resistance (Rp genes); maintain balanced soil nitrogen."
    },
    "Corn__gray_leaf_spot": {
        "crop": "Corn (Maize)",
        "condition": "Gray Leaf Spot",
        "pathogen_type": "Fungal (Cercospora zeae-maydis)",
        "severity": "High",
        "symptoms": "Rectangular, brown to gray necrotic lesions bordered strictly by leaf veins, coalescing under high humidity.",
        "cultural_actions": "Implement 1–2 year crop rotation out of corn; avoid continuous conservation tillage in high-risk zones.",
        "organic_remedies": "Trichoderma harzianum soil inoculants to enhance crop vigor; bio-fungicide foliar applications.",
        "chemical_treatments": "Trifloxystrobin, Prothioconazole, or Azoxystrobin applied around silking (VT–R1 growth stage).",
        "prevention": "Select resistant hybrids; practice residue management to accelerate breakdown of infected corn debris."
    },
    "Corn__northern_leaf_blight": {
        "crop": "Corn (Maize)",
        "condition": "Northern Corn Leaf Blight",
        "pathogen_type": "Fungal (Setosphaeria turcica)",
        "severity": "High",
        "symptoms": "Long, elliptical cigar-shaped grayish-green lesions that turn tan as leaf tissue desiccates.",
        "cultural_actions": "Deep tillage to bury infected residues; rotation with soybeans, wheat, or cover crops.",
        "organic_remedies": "Neem-based botanical extracts combined with potassium bicarbonate foliar sprays.",
        "chemical_treatments": "Metconazole, Pyraclostrobin, or Propiconazole when lesions appear on the third leaf below the ear.",
        "prevention": "Plant hybrids featuring Ht gene resistance; monitor fields weekly during humid weather."
    },

    # Tomato
    "Tomato__early_blight": {
        "crop": "Tomato",
        "condition": "Early Blight",
        "pathogen_type": "Fungal (Alternaria solani)",
        "severity": "High",
        "symptoms": "Dark concentric 'target-board' spots on older lower leaves, surrounded by yellow chlorotic halos.",
        "cultural_actions": "Prune lower foliage (bottom 12–18 inches); use plastic or organic mulch to prevent rain-splash from soil.",
        "organic_remedies": "Copper octanoate, Bacillus subtilis (Cease/Serenade), or baking soda + horticultural oil spray.",
        "chemical_treatments": "Chlorothalonil, Mancozeb, or Difenoconazole applied at early detection on a 7–14 day schedule.",
        "prevention": "3–4 year crop rotation away from solanaceous crops; drip irrigation only (keep foliage dry)."
    },
    "Tomato__late_blight": {
        "crop": "Tomato",
        "condition": "Late Blight",
        "pathogen_type": "Oomycete / Water Mold (Phytophthora infestans)",
        "severity": "Critical",
        "symptoms": "Large, dark water-soaked lesions that rapidly expand; white fuzzy fungal growth on undersides during wet weather.",
        "cultural_actions": "IMMEDIATE ACTION: Uproot and bag severely infected plants; do NOT compost infected vines.",
        "organic_remedies": "Copper hydroxide or copper sulfate preventative sprays; bio-stimulants to activate systemic acquired resistance (SAR).",
        "chemical_treatments": "Mandipropamid, Cymoxanil, Propamocarb, or Fluopicolide combined with protectant fungicides (Mancozeb).",
        "prevention": "Destroy cull piles and volunteer tomato/potato plants; use certified disease-free transplants."
    },
    "Tomato__leaf_mold": {
        "crop": "Tomato",
        "condition": "Leaf Mold",
        "pathogen_type": "Fungal (Passalora fulva)",
        "severity": "Moderate",
        "symptoms": "Pale greenish-yellow patches on upper leaf surfaces; olive-green to brown velvety mold on lower surface.",
        "cultural_actions": "Improve greenhouse ventilation; space plants widely to reduce relative humidity below 85%.",
        "organic_remedies": "Copper sprays or Reynoutria sachalinensis extract (Regalia) to boost leaf cuticle resilience.",
        "chemical_treatments": "Chlorothalonil, Mancozeb, or Boscalid + Pyraclostrobin.",
        "prevention": "Select Cf-resistant varieties; maintain warm daytime air circulation with exhaust fans."
    },
    "Tomato__spider_mites": {
        "crop": "Tomato",
        "condition": "Two-Spotted Spider Mite Damage",
        "pathogen_type": "Pest / Arachnid (Tetranychus urticae)",
        "severity": "Moderate to High",
        "symptoms": "Fine yellow stippling on leaves, bronzing, drying, and fine webbing on leaf undersides and growing tips.",
        "cultural_actions": "Rinse foliage with high-pressure water sprays; eliminate weeds that harbor alternate mite hosts.",
        "organic_remedies": "Introduce predatory mites (Phytoseiulus persimilis); apply insecticidal soaps, Neem oil, or Rosemary oil.",
        "chemical_treatments": "Abamectin, Bifenazate, or Spiromesifen; rotate modes of action to prevent rapid resistance buildup.",
        "prevention": "Avoid dusty field conditions; prevent over-fertilizing with nitrogen which increases mite fertility."
    },
    "Tomato__bacterial_spot": {
        "crop": "Tomato",
        "condition": "Bacterial Spot",
        "pathogen_type": "Bacterial (Xanthomonas spp.)",
        "severity": "High",
        "symptoms": "Small, dark circular spots on leaves often water-soaked and surrounded by halos; rough scabby fruit lesions.",
        "cultural_actions": "Avoid working in fields when foliage is wet; sanitize stakes, cages, and pruning shears between plants.",
        "organic_remedies": "Fixed copper bactericides tank-mixed with Mancozeb (improves copper efficacy); bacteriophage bio-controls.",
        "chemical_treatments": "Streptomycin (where approved) or copper-mancozeb combinations applied preventively.",
        "prevention": "Purchase hot-water treated or certified disease-free seeds; eliminate solanaceous weeds."
    },
    "Tomato__mosaic_virus": {
        "crop": "Tomato",
        "condition": "Tomato Mosaic Virus (ToMV)",
        "pathogen_type": "Viral (Tobamovirus)",
        "severity": "High",
        "symptoms": "Mottled light and dark green patterns on leaves, fern-like leaf distortion, stunted growth, uneven fruit ripening.",
        "cultural_actions": "Workers should wash hands with soap and water after handling tobacco; remove infected plants immediately.",
        "organic_remedies": "No cure once infected; spray milk solution (20%) during transplanting to inhibit mechanical transmission.",
        "chemical_treatments": "No chemical control for viral pathogens. Focus entirely on vector/contact hygiene.",
        "prevention": "Plant resistant cultivars (labeled 'Tm' or 'ToMV'); sterilize greenhouse tools in 10% bleach."
    },

    # Potato
    "Potato__early_blight": {
        "crop": "Potato",
        "condition": "Early Blight",
        "pathogen_type": "Fungal (Alternaria solani)",
        "severity": "Moderate to High",
        "symptoms": "Brown circular spots with concentric rings on older foliage; lesions may coalesce causing leaf defoliation.",
        "cultural_actions": "Maintain optimal vine nutrition; harvest tubers only when vines are fully mature to avoid skinning.",
        "organic_remedies": "Copper fungicides, Bacillus amyloliquefaciens, and compost teas to outcompete foliar pathogens.",
        "chemical_treatments": "Chlorothalonil, Mancozeb, or Difenoconazole applied when rows close.",
        "prevention": "Ensure adequate nitrogen and potassium; avoid overhead sprinklers in late afternoons."
    },
    "Potato__late_blight": {
        "crop": "Potato",
        "condition": "Late Blight",
        "pathogen_type": "Oomycete (Phytophthora infestans)",
        "severity": "Critical",
        "symptoms": "Rapidly spreading water-soaked blackish lesions; white mold on leaf underside; foul odor from decaying vines and tubers.",
        "cultural_actions": "Kill infected vines with flail or desiccant 2 weeks before harvest; store tubers only under dry, cool ventilation.",
        "organic_remedies": "Preventive copper sulfate applications ahead of prolonged cool, rainy periods.",
        "chemical_treatments": "Cymoxanil, Mandipropamid, Dimethomorph, or Fluopicolide.",
        "prevention": "Plant certified disease-free seed tubers; eliminate volunteer potato plants and cull piles."
    },

    # Rice
    "Rice__leaf_blast": {
        "crop": "Rice",
        "condition": "Leaf Blast",
        "pathogen_type": "Fungal (Magnaporthe oryzae)",
        "severity": "Critical",
        "symptoms": "Spindle-shaped or diamond-shaped lesions with gray centers and dark brown margins.",
        "cultural_actions": "Avoid excessive nitrogen fertilization; manage field water depth (continuous flooding reduces blast severity).",
        "organic_remedies": "Foliar silica fertilizers (strengthens plant cell walls against penetration); Pseudomonas fluorescens seed treatment.",
        "chemical_treatments": "Tricyclazole, Isoprothiolane, or Kasugamycin applied at tillering and panicle emergence.",
        "prevention": "Use blast-resistant cultivars; treat seeds with fungicide before sowing."
    },
    "Rice__brown_spot": {
        "crop": "Rice",
        "condition": "Brown Spot",
        "pathogen_type": "Fungal (Bipolaris oryzae)",
        "severity": "Moderate",
        "symptoms": "Small, oval, evenly distributed brown lesions resembling sesame seeds across leaf blades.",
        "cultural_actions": "Correct soil nutrient deficiencies (especially potassium, silicon, and zinc); improve soil aeration.",
        "organic_remedies": "Trichoderma viride seed dressing; foliar spray of seaweed and micro-nutrient extracts.",
        "chemical_treatments": "Propiconazole, Mancozeb, or Carbendazim applied upon initial spotting.",
        "prevention": "Test and balance soil fertility; treat seeds in hot water (53–54°C for 10–12 min) before sowing."
    },

    # Peach
    "Peach__bacterial_spot": {
        "crop": "Peach",
        "condition": "Bacterial Spot",
        "pathogen_type": "Bacterial (Xanthomonas arboricola pv. pruni)",
        "severity": "High",
        "symptoms": "Angular, purple-brown water-soaked spots on leaves that drop out creating a 'shot-hole' look; cracked fruit.",
        "cultural_actions": "Avoid pruning in damp weather; construct windbreaks to reduce windblown sand abrasions that introduce bacteria.",
        "organic_remedies": "Copper bactericides applied during dormant and bud-swell stages (avoid high rates after petal fall to prevent leaf burn).",
        "chemical_treatments": "Oxytetracycline or low-rate fixed copper formulations applied on weekly intervals through shuck split.",
        "prevention": "Plant tolerant varieties (e.g., Candor, Dixired, Sentinel); avoid overhead orchard sprinklers."
    },

    # Generic Healthy Condition
    "__healthy": {
        "crop": "General Crop",
        "condition": "Healthy Foliage",
        "pathogen_type": "Abiotic / Physiological (No Disease Detected)",
        "severity": "Optimal",
        "symptoms": "Vibrant leaf pigmentation, uniform vascular structure, no active necrotic or chlorotic lesions.",
        "cultural_actions": "Continue current irrigation, balanced fertilization, and routine integrated pest management (IPM) scouting.",
        "organic_remedies": "Maintain soil organic matter with compost, beneficial mycorrhizae, and foliar seaweed bio-stimulants.",
        "chemical_treatments": "No chemical treatment required. Avoid unnecessary pesticide applications to protect beneficial insects.",
        "prevention": "Monitor weather patterns and regional pest alerts to schedule preventative cultural actions."
    }
}

def format_label(raw: str) -> str:
    """Format 'Tomato__early_blight' into 'Tomato — Early Blight'."""
    if not raw:
        return "Unknown"
    parts = raw.split("__")
    crop = parts[0].replace("_", " ").title()
    if len(parts) > 1:
        condition = parts[1].replace("_", " ").title()
        return f"{crop} — {condition}"
    return crop

def get_disease_info(raw_label: str) -> Dict[str, Any]:
    """Retrieve or generate clinical agronomic advice for a given disease class."""
    if not raw_label:
        return DISEASE_DB["__healthy"]

    # Direct match
    if raw_label in DISEASE_DB:
        return DISEASE_DB[raw_label]

    # Check for healthy condition
    if "healthy" in raw_label.lower():
        crop_name = raw_label.split("__")[0].replace("_", " ").title()
        return {
            "crop": crop_name,
            "condition": "Healthy Foliage",
            "pathogen_type": "No Active Pathogen Detected",
            "severity": "Optimal",
            "symptoms": f"Turgid, intact {crop_name} leaf tissue with normal chlorophyll distribution. No visible sporulation or necrosis.",
            "cultural_actions": "Maintain routine agronomic management, optimal soil moisture, and balanced N-P-K nutrition.",
            "organic_remedies": "Apply beneficial foliar bio-fertilizers (e.g., seaweed extract, compost tea) to sustain natural defenses.",
            "chemical_treatments": "No chemical intervention needed. Protect natural pollinator and predator populations.",
            "prevention": "Continue standard field scouting and hygiene practices."
        }

    # Intelligent fallback based on pathogen keywords
    crop_name = raw_label.split("__")[0].replace("_", " ").title()
    cond_raw = raw_label.split("__")[1] if "__" in raw_label else raw_label
    cond_clean = cond_raw.replace("_", " ").title()
    lcond = cond_raw.lower()

    if any(k in lcond for k in ["blight", "rot", "scab", "rust", "mold", "mildew", "spot", "blast"]):
        ptype = "Fungal Pathogen"
        severity = "Moderate to High"
        remedy_org = "Foliar copper-based sprays, sulfur formulations, or bio-fungicides (Bacillus subtilis)."
        chem = "Broad-spectrum protectant fungicide (Mancozeb / Chlorothalonil) or systemic triazole/strobilurin."
    elif any(k in lcond for k in ["bacterial", "canker"]):
        ptype = "Bacterial Pathogen"
        severity = "High"
        remedy_org = "Fixed copper sprays combined with sanitized cultural practices; avoid wet canopy handling."
        chem = "Copper hydroxide/oxychloride applications; ensure clean certified propagation stock."
    elif any(k in lcond for k in ["virus", "mosaic", "curl", "streak", "mottle"]):
        ptype = "Viral Pathogen (Vector-Borne)"
        severity = "High to Critical"
        remedy_org = "Control insect vectors (whiteflies, aphids, thrips) using yellow sticky traps and insecticidal soaps."
        chem = "No cure for viral infections. Manage vector insects using approved selective insecticides."
    elif any(k in lcond for k in ["mite", "pest", "whitefly", "worm", "caterpillar"]):
        ptype = "Insect / Arthropod Pest"
        severity = "Moderate to High"
        remedy_org = "Neem oil spray, horticultural insecticidal soap, or introduction of beneficial predatory mites/insects."
        chem = "Targeted selective miticide or insecticide; rotate modes of action to limit pest resistance."
    else:
        ptype = "Suspected Pathological Condition"
        severity = "Moderate"
        remedy_org = "Isolate symptomatic plants; apply broad-spectrum organic bio-protective sprays."
        chem = "Consult local university extension or certified agricultural advisor before chemical application."

    return {
        "crop": crop_name,
        "condition": cond_clean,
        "pathogen_type": ptype,
        "severity": severity,
        "symptoms": f"Observable foliar discoloration, chlorosis, or necrotic lesions characteristic of {cond_clean} on {crop_name}.",
        "cultural_actions": "Prune severely affected leaves, improve canopy airflow, and ensure drip irrigation to avoid canopy wetting.",
        "organic_remedies": remedy_org,
        "chemical_treatments": chem,
        "prevention": "Employ 3-year crop rotations, use certified disease-free seed/seedlings, and sanitize tools regularly."
    }
