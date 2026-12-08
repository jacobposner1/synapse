# How Synapse in Motion was made

Jacob Posner (UC Berkeley, Molecular and Cell Biology) built this model in conversation with Claude, Anthropic's AI assistant, in autumn 2026 while learning neurexin biology. The work had two phases. First came a series of research conversations, which set what the model should say. Then came the build, which turned those conversations into one interactive HTML page. This document lays out both phases so that someone else can check the choices, reuse the approach, or build their own version.

## 1. Research conversations

Each topic began as a question about synaptic biology. The answers drew on primary papers and reviews, with the citations checked through PubMed. The table below lists the questions that ended up shaping the page.

| When (2026) | Question | What it gave the model |
|---|---|---|
| Sep 22 | How do voltage-gated Ca²⁺ channels trigger vesicle release, and which way does the signal go? | Cav2 channels at the active zone, Ca²⁺ nanodomains, synaptotagmin and SNARE-driven fusion, and retrograde signalling as a modulator only |
| Oct 5 | Which splicing factors regulate neurexins? | The STAR family (SAM68, SLM1, SLM2) as the best-supported regulators of splice site 4 (SS4), and which candidates are weaker |
| Oct 8 | How do endocannabinoids suppress release? What does the Cav α1 subunit look like? | 2-AG → CB1 → Gβγ inhibition of Cav2, which became the "CB1 · 2-AG" brake in the β-neurexin knockout model |
| Oct 12 | Build a full map of human neurexin isoforms, ligands, glycans and regulators | The isoform architecture (α, β, γ; SS1–SS6), the ligand-by-domain rules, the heparan sulfate partnerships and the regulator table. This became the "Neurexin Atlas", the knowledge base behind the isoform builder and the Handshake. A checking pass caught one error: C1QL2/3 binding depends on SS5, not SS4. |
| Oct 17 | Are neurexin isoforms the same in humans and mice? | Genes and splice sites are conserved and ~98–99% of the protein sequence is identical, but how much each isoform is used differs. That's why the page doesn't present SS4 choice as universal. |
| Oct 18 | What does knocking out SLM2 do to neurexin isoforms? | SLM2 loss shifts neurexins toward SS4+ without changing their total amount. That's the basis for treating SS4 as a cell-type variable (Traunmüller et al. 2016; Nguyen et al. 2016). |
| Oct 26 | What exactly is "synaptic strength"? | Quantal analysis (N × p × q), so the "Strength" readout combines docked release sites (N, p) with AMPA receptors (q) |

## 2. Building the page

The page was written as a single self-contained HTML file. Each view is drawn on a `<canvas>` by plain JavaScript, with no libraries. It was built up over several sessions, roughly in this order:

1. **Active zone, to scale.** One release site drawn at 4 px per nanometre: 5 nm bilayers, a 20 nm cleft, 42 nm vesicles. Docking, priming (Munc13, Munc18-1), Ca²⁺ entry through Cav2.1, and fusion are animated as numbered steps, with a scrubber and an oscilloscope-style trace. Toxin and disease models (botulinum and tetanus toxins, Lambert–Eaton antibodies, and synaptotagmin-1, Munc13 and STXBP1 loss) each switch off one component, so you can watch release fail at that step.
2. **Whole synapse and whole neuron.** These zoomed-out views show where the release site sits, and how a neuron adds up excitatory and inhibitory inputs. In the neuron view you can place the inhibition on the dendrites or on the soma and axon initial segment. The Munc13 loss model in the active zone also covers the UNC13A cryptic exon linked to ALS.
3. **Splicing map and isoform builder.** These views draw on the Neurexin Atlas research. The map marks every release-site protein known to be alternatively spliced. The builder assembles a single neurexin from gene (1/2/3), promoter (α/β/γ) and splice inserts.
4. **The Neurexin Handshake.** This was built as a separate page and then added as the sixth view. It covers neurexin–neuroligin signalling, a ledger of what strengthens or weakens it, and six genotype models compared against wild type. Two models can be run side by side, with the differences highlighted.
5. **Publishing (15 Nov 2026).** The page went up on GitHub Pages, and QR codes pointing to the live site were added to two poster figures (see `figures/`).

### Design rules followed throughout

- **Scale before style.** Molecules are drawn at their real sizes wherever possible. The footer says where the drawing departs from scale, for example the α-latrotoxin tetramer, which is larger than the cleft.
- **One colour per molecule, used everywhere.** A single set of CSS tokens (`--nrx` neurexin, `--nl` neuroligin, `--glu` glutamate, `--ca` Ca²⁺, `--good`/`--bad` for strengthen/weaken) is shared by every view and by the poster figures.
- **Say where a claim is weak.** Disputed findings are labelled on the page, for example Aβ binding to neuroligin-1 and whether cerebellin-1 drives synapse formation or only maintains synapses. Newer, less-replicated results are flagged too, such as the neurexin-2 deletion. Cell-type exceptions are spelled out, for example SS4+ dominance at cerebellar parallel fibres.
- **Every model cites its source.** Each genotype card and each toxin or disease step carries a short citation, and [REFERENCES.md](../REFERENCES.md) expands these into full references.
- **Illustrative, not quantitative.** The strength and bond traces show direction and timing, not measured values, and the page says so under the chart.

## 3. Changes since publishing

| Date | Change |
|---|---|
| 15 Nov 2026 | First version published, and QR codes pointed at the live site |
| 8 Dec 2026 | Added README, references, this document, MIT license, the standalone Handshake and `tools/handshake.py`. Fixed one citation: the β-neurexin knockout card now gives Anderson et al. 2015 as *Cell* (it previously said *Neuron*). |

## 4. Building your own version

Any capable AI assistant can help you build something like this, and the same workflow works for other systems. These steps worked here:

1. **Ask the biology questions first, separately from the build.** Ask for primary sources and have the citations checked against PubMed. Treat this phase as the specification for the model.
2. **Describe the page in terms of scale and behaviour, not appearance.** For example: *"Draw a glutamatergic active zone at 4 px per nm on a canvas: 20 nm cleft, 42 nm vesicles, Cav2.1, Munc13, Munc18-1, SNAREs and synaptotagmin. Animate docking → priming → Ca²⁺ entry → fusion as numbered steps with a scrubber. Hovering any protein shows what it does and a citation."*
3. **Add one view or model at a time,** and ask for a pass that checks every claim against its cited source before moving on. That kind of pass caught the C1QL/SS5 error above.
4. **Fix the colour tokens early** and reuse them across every view and figure.
5. **Keep it to one HTML file.** It can then be hosted anywhere, opened offline, and edited without a toolchain.

To change this model directly, start from `index.html`. The README explains how it's organised.
