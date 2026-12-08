# Synapse in Motion

An interactive, animated model of a glutamatergic synapse, drawn close to scale, that runs in any web browser.

<p align="center">
  <a href="https://jacobposner1.github.io/synapse/"><img alt="Open the live app" src="https://img.shields.io/badge/%E2%96%B6%20Open%20the%20live%20app-jacobposner1.github.io%2Fsynapse-2ea44f?style=for-the-badge"></a>
</p>

<p align="center"><b><a href="https://jacobposner1.github.io/synapse/">https://jacobposner1.github.io/synapse/</a></b><br>
Runs in any browser, on a computer, tablet or phone. Nothing to install.</p>

## Open the app

| Option | Link |
|---|---|
| **In your browser** (recommended) | **[jacobposner1.github.io/synapse](https://jacobposner1.github.io/synapse/)** |
| **Go straight to one view** | [Active zone](https://jacobposner1.github.io/synapse/) · [Whole synapse](https://jacobposner1.github.io/synapse/#whole-synapse) · [Whole neuron](https://jacobposner1.github.io/synapse/#neuron) · [Splicing map](https://jacobposner1.github.io/synapse/#splicing) · [Isoform builder](https://jacobposner1.github.io/synapse/#isoform) · [Neurexin Handshake](https://jacobposner1.github.io/synapse/#neurexin) |
| **Neurexin Handshake on its own page** | [Standalone Handshake](https://jacobposner1.github.io/synapse/standalone/neurexin-handshake.html) |
| **On your phone** | Scan the QR code below with your camera |
| **Offline, as one file** | Open [`index.html`](index.html), click the **Download raw file** button (↓) at the top right, then open the saved file in any browser |
| **Offline, everything** | [Download the whole repo as a ZIP](https://github.com/jacobposner1/synapse/archive/refs/heads/main.zip), unzip it and open `index.html` |

<p align="center"><img alt="QR code linking to the live app" src="figures/synapse-qr.svg" width="180"></p>

**Make it your own.** The whole app is one HTML file, so you can download it and change it however you like: in any text editor, with Python (the repo's [`tools/handshake.py`](tools/handshake.py) is an example), or by giving the file to your preferred AI model and asking it for the changes you want, such as new proteins, different colours or translated text. Then open the edited file in a browser to see the result. [More on editing below.](#use-it-download-it-change-it)

## What's in it

The page has six views. You can link straight to most of them:

| View | What it shows | Direct link |
|---|---|---|
| Active zone · to scale | One release site at 4 px per nm: vesicle docking, priming, Ca²⁺ entry and fusion, plus toxin and disease models | [opens first](https://jacobposner1.github.io/synapse/) |
| Whole synapse | The full presynaptic terminal, cleft and spine | [`#whole-synapse`](https://jacobposner1.github.io/synapse/#whole-synapse) |
| Whole neuron | A neuron adding up excitatory and inhibitory inputs | [`#neuron`](https://jacobposner1.github.io/synapse/#neuron) |
| Splicing map | Every alternatively spliced protein at the release site | [`#splicing`](https://jacobposner1.github.io/synapse/#splicing) |
| Isoform builder | Build single neurexin isoforms (gene, α/β/γ form, splice inserts) | [`#isoform`](https://jacobposner1.github.io/synapse/#isoform) |
| **The Neurexin Handshake** | Neurexin–neuroligin signalling: which partners strengthen or weaken it, and six genotype models next to wild type (α- and β-neurexin knockouts, NRXN1 deletion, neurexin-2 deletion, neurexin-3 SS4 locked on or off). You can compare two models side by side. | [`#neurexin`](https://jacobposner1.github.io/synapse/#neurexin) |

Hover over or tap any protein to see what it does and where the claim comes from.

**Scope.** This is a teaching and discussion model, not a simulation. The strength and bond curves are illustrative, not measured, and some disruptors are shown together even though they act at different synapses or in different disease models. Claims that are disputed in the literature are marked as disputed on the page. Every source is listed in [REFERENCES.md](REFERENCES.md).

## Use it, download it, change it

Everything is plain HTML, CSS and JavaScript in one file. There's no build step, framework or server. Fonts load from Google Fonts, and if they can't load the page falls back to system fonts.

- **View it offline:** download [`index.html`](index.html) (or the whole repo with **Code → Download ZIP**) and open it in a browser.
- **Host your own copy:** fork the repo, then turn on **Settings → Pages → Deploy from branch → `main` / root**. Your copy will be at `https://<your-username>.github.io/synapse/`.
- **Edit it:** open `index.html` in any text editor and reload the browser to see your changes.
- **Edit it with Python or AI:** the file is plain text, so a Python script can read and rewrite it, and any AI model can work on it. Give the model `index.html` (or `standalone/neurexin-handshake.html` for just the Handshake) and describe what to change. Then open the result in a browser to check it. The notes below tell you, or the model, where each part lives.

### Where things are in `index.html`

- **Colours:** CSS custom properties at the top (`--nrx` neurexin, `--nl` neuroligin, `--glu` glutamate, `--ca` Ca²⁺, `--good` strengthens, `--bad` weakens, and so on). Changing a token recolours every view that uses it, and there's a dark-theme set as well.
- **Views:** the buttons with `data-view="zoom | whole | neuron | splice | iso | nrx"` switch between views. Each view is drawn on a `<canvas>` by the script at the bottom of the file.
- **Text:** step titles, descriptions, protein tooltips and citations are plain JavaScript objects (look for `STEPS`, `P` and `SCEN`), so you can change the wording without touching the drawing code.
- **The Neurexin Handshake** is its own page, embedded as a string (`NRX_SRC`) and shown in an iframe. To edit it on its own:

  ```bash
  python3 tools/handshake.py extract   # writes standalone/neurexin-handshake.html
  # edit standalone/neurexin-handshake.html and open it in a browser
  python3 tools/handshake.py embed     # puts your edited version back into index.html
  ```

  `standalone/neurexin-handshake.html` also works by itself as a single-page version of the Handshake.

### Files

```
index.html                         the whole site (all six views)
standalone/neurexin-handshake.html The Neurexin Handshake as a standalone page
tools/handshake.py                 moves the Handshake in and out of index.html
figures/                           poster figures made from the site, and the QR code
REFERENCES.md                      all 47 sources cited on the page, with DOIs and PubMed links
docs/HOW-IT-WAS-MADE.md            how the page was researched and built, and how to build your own
LICENSE                            MIT
```

## How it was made

The model was researched and built in conversation with Claude (Anthropic), in autumn 2026. The literature was checked against PubMed along the way. [docs/HOW-IT-WAS-MADE.md](docs/HOW-IT-WAS-MADE.md) covers the research questions, the design decisions, a timeline, and a guide to building something similar.

## Citing

If you use or adapt this, please link back to the repo:

> Posner J. *Synapse in Motion: an interactive model of the glutamatergic synapse* (2026). https://github.com/jacobposner1/synapse

For scientific claims, please cite the primary papers in [REFERENCES.md](REFERENCES.md) rather than this page.

## License

MIT, see [LICENSE](LICENSE). You can copy, modify and redistribute this, including in teaching materials, as long as the copyright notice stays with it.

Corrections are welcome: open an issue or a pull request.
