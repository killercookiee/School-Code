# C5 repair (25 Nov 2026): operating temperature of course reference [5]

## What was added
- **Sources opened.** These are the SI of Maher et al., Nat. Commun. 15, 3334 (2024) (`Research/papers/maher2024cmos_si.pdf`, 10 pages) and its peer-review file (`maher2024cmos_pr.pdf`). Both are part of the article, so both are cited as `\cite{maher2024cmos}`. I also read the `[Temperatures]` header block of all 43 waveform files in the Zenodo data set (doi 10.5281/zenodo.10879440), using HTTP range requests of the first 9 kB of each file. The extract is in `Research/notes/C5_zenodo_temperature_headers.txt`.
- **C5, Findings, Maher source block.** A new paragraph, "Operating temperature of [5]", covers:
  - the SI's stated reason for running at 220 K;
  - the temperature scan of SI Table S1;
  - that the scan was added in revision at the referee's request;
  - why the time scale is milliseconds (C_L >= 10 nF chosen for signal resolution).
- **New Table C5:tab:maherT.** It gives every experiment of [5], with its SI parameters, its data file and the logged stage temperature. Files are matched to SI rows on V_DD, R_S, C_L, C_c, C_SHIL and the SHIL frequency; the match is ours.
- **New figure C5:fig:maherT** (`figures/C5/own_maher_temperature.png`, script `Research/simulations/C5_maher_temperature.py`). It plots the thresholds and frequency against temperature from SI Table S1, with R5C5 marked.
- **Other C5 edits:**
  - The Fig. 1 caption no longer says the thresholds are "very similar".
  - The source-block sentences "SI not read" are replaced.
  - The temperature cell of the comparison table is corrected.
  - The caution box: the old `\unverified` reasoning (faster recovery) is replaced by the SI's reason.
  - A new takeaway.
  - ourlab: a corrected "Device versus device" paragraph, a new "Operating temperature" paragraph with the thermal-margin arithmetic, and an updated talk sentence.
  - A new Q&A: "why 220 K?".
- **Notes.** `notes/C5.json` has an updated summary, 6 new key_numbers, the new figure, the new exam question and updated doubts.
- **One-line corrections:**
  - C4: the Fig. 1 caption and the Maher trust sentence.
  - E1: the takeaway, the Maher block and the figure caption.
  - F3: the takeaway, the Maher block and the table cell.
  - All of C4, E1, F3 and C5 build CHAPTER OK.

## Key result
Course reference [5] ran cold on purpose: its SI says the supply range in which a device oscillates narrows on warming, so with device spread no common V_DD fits all devices (none oscillated together at 320 K). The data-file headers put the headline Max-cut runs (graph C at 62 %, graph E) at 220 K with no network result documented at room temperature, and at room temperature their thresholds are 1.12/0.29 V against our R5C5's 2.79/0.29 V, so the old "very similar thresholds" held only against their cold device.

## What I could not do
- **No temperature in the paper or SI.** Neither states the temperature of the individual network runs; Tables S2–S5 have no temperature column. The per-run temperatures come from data-file headers matched to SI rows by parameters, which is our inference.
- **Frozen temperature value.** 13 of the 43 files show the frozen value 290.000/288.880 K, which is why they are listed as "not logged". These include graph G (9 nodes), graphs D and A, the freeze-out set and three of the four maps. Their real temperature is unknown; graph G was recorded in the same session as live 220 K runs.
- **Unmatched runs.** No waveform file exists for the Max-3SAT runs or for the Fig. 1d trace. One 5-node op-amp-SHIL file and one uncoupled 9-device file match no SI row.
- **Sensors, Fig. 1b, graph E.** Sensor 2 reads 2.5–4.8 K below sensor 1, and the paper does not say which sensor is at the chip. The temperature of Fig. 1b is not stated; matching its thresholds (about 2.6/0.5 V) to the 220 K row is an inference. Graph E is called a Möbius ladder only in its file name, which is not confirmed, so the chapter calls it graph E.
- **Zenodo citation.** The data set has a DataCite DOI with no Crossref record, so doi2bib.py refused it (HTTP 404). No hand-made BibTeX entry was written. The data set is cited in the text by its DOI, through the Data availability statement of maher2024cmos.
- **Cause of our wide window.** Why R5C5 has a 2.5 V window with only a 36 K thermal margin is not established (geometry, R_HRS and thermal resistance are candidates; their 41 K margin at 300 K uses a T_IMT of 68 C borrowed from the group's process paper). The comparison with the G2a slope prediction of -60 mV/K needs a second stage temperature.
