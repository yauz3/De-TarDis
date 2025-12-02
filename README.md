# De-TarDis: Decoy-Target Discovery Database Integrating Off-Targets, Promiscuity, Adverse/Side-Effects, and Screening Panels via Reciprocal Rank Fusion for Safety Assessment

This repository accompanies the paper:

**“De-TarDis: Decoy-Target Discovery Database Integrating Off-Targets, Promiscuity, Adverse/Side-Effects, and Screening Panels via Reciprocal Rank Fusion for Safety Assessment”**

---

## What is De-TarDis?

De-TarDis (**De**coy-**Tar**get **Dis**covery Database) is a safety-focused, rank-ordered collection of protein targets that medicinal chemists and computational modelers typically want to **avoid** hitting.

In drug discovery, virtual screening and AI models usually optimize compounds for a single “intended” target. However, project failures often arise from the *other* targets a compound binds:  

- **Off-target proteins**  
- **Highly promiscuous (multi-target) proteins**  
- **Targets implicated in adverse and side effects**  
- **Proteins routinely monitored in safety screening panels (e.g., hERG, key GPCRs, ion channels)** :contentReference[oaicite:0]{index=0}  

De-TarDis addresses the lack of a unified resource for these *“do-not-hit”* proteins by:

- Collecting **49 safety-relevant target lists** from the literature and public databases. :contentReference[oaicite:1]{index=1}  
- Organizing them into **five evidence groups**:  
  1. Off-target  
  2. Promiscuous target  
  3. Adverse-effect–target  
  4. Side-effect–target  
  5. Safety-check target (e.g., Eurofins-like panels) :contentReference[oaicite:2]{index=2}  
- Harmonizing all identifiers to **UniProtKB** to remove duplicates and inconsistent naming. :contentReference[oaicite:3]{index=3}  
- Applying **Reciprocal Rank Fusion (RRF)** to merge heterogeneous rankings into a **single, robust global order** that rewards targets consistently flagged across independent sources. :contentReference[oaicite:4]{index=4}  

The result is a consolidated, plug-and-play list of **“avoid-these-targets”** for computational campaigns. It is designed to be integrated directly into:

- **Virtual screening** (docking, pharmacophore, ML-based screening)  
- **Selectivity filtering and hit triage**  
- **Hit-to-lead and lead optimization**  
- **Decoy/“not-to-hit” target selection for risk assessment** :contentReference[oaicite:5]{index=5}  

By screening candidate compounds against De-TarDis early, users can anticipate selectivity liabilities and reduce **late-stage, ADMET-driven surprises** in drug discovery. :contentReference[oaicite:6]{index=6}  

---

## Typical Use Cases

- **Safety-aware virtual screening**  
  Add De-TarDis targets as a parallel panel to your main target to flag molecules that strongly bind high-risk proteins.

- **Target triage and prioritization**  
  Use the RRF rank to down-prioritize projects centered on extremely high-risk targets.

- **Benchmarking & methods development**  
  Incorporate De-TarDis into docking/ML benchmarks that explicitly evaluate off-target and safety-related behavior.

---

## Repository Contents (suggested)

You can adapt this section to match your actual files:

- `data/` – De-TarDis target lists, unified UniProtKB IDs, group annotations, and global RRF ranks.  
- `scripts/` – Example code for:
  - Loading the De-TarDis table
  - Filtering by evidence group (off-target, promiscuous, etc.)
  - Integrating De-TarDis into a virtual screening or ML pipeline  
- `docs/` – Additional documentation, figures, and example workflows from the paper.

---

## How to Cite

If you use De-TarDis in your work, please cite the original paper:

```text
Y. S. Ugurlu et al., "De-TarDis: Decoy-Target Discovery Database Integrating Off-Targets,
Promiscuity, Adverse/Side-Effects, and Screening Panels via Reciprocal Rank Fusion for Safety Assessment",
International Journal of Advances in Engineering and Pure Sciences, YEAR, VOLUME(ISSUE), PAGES.
