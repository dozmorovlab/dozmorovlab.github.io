---
layout: page
title: Software
group: navigation
permalink: "software.html"
description: "Open-source software from the Dozmorov Lab: Bioconductor R packages and Python tools for Hi-C, TADs, epigenomics, and genome annotation."
---
{% include JB/setup %}

# Software

All our software is free and open source, available on [GitHub](https://github.com/dozmorovlab).

## Python

- [**EpiTADformer**](https://github.com/dozmorovlab/EpiTADformer) - A transformer-based model for high-resolution TAD boundary detection using epigenomic signal embeddings
<br>[ [GitHub](https://github.com/dozmorovlab/EpiTADformer), [Preprint](https://doi.org/10.64898/2026.01.20.700691), [Paper](https://doi.org/10.1093/bioinformatics/btag892) ]

## Bioconductor R packages

We implement our methods as R packages deployed on [Bioconductor](https://www.bioconductor.org).

- [**scHiCcompare**](https://bioconductor.org/packages/scHiCcompare/) - Differential interaction detection in single-cell Hi-C data. Includes imputation, normalization, and differential interaction detection between two groups of scHi-C matrices
<br>[ [Bioconductor](https://bioconductor.org/packages/scHiCcompare/), [GitHub](https://github.com/dozmorovlab/scHiCcompare), [Preprint](https://doi.org/10.1101/2024.11.06.622369), [Paper](https://doi.org/10.1016/j.jmb.2025.169155) ]

- [**preciseTAD**](https://bioconductor.org/packages/preciseTAD) - Prediction of boundaries of topologically associating domains (TADs) and chromatin loops from epigenomic data at base-level precision. [preciseTADhub](https://bioconductor.org/packages/preciseTADhub/) - Pre-trained random forest models obtained using preciseTAD. [preciseTAD-predicted boundaries for 60 cell lines](https://drive.google.com/drive/folders/15Rc6PhrrBjThwE-5dSyNX-ILELaUu6uG?usp=sharing) - BED files, hg38
<br>[ [Bioconductor](https://bioconductor.org/packages/preciseTAD/), [GitHub](https://github.com/dozmorovlab/preciseTAD), [Paper](https://doi.org/10.1093/bioinformatics/btab743) ]

- [**excluderanges**](https://bioconductor.org/packages/excluderanges) - Genomic ranges of deny (aka problematic, exclusion, blacklisted) regions that should be avoided when working with genomic data. For human, mouse, and selected other organisms.
<br>[ [Bioconductor](https://bioconductor.org/packages/excluderanges/), [GitHub](https://github.com/dozmorovlab/excluderanges), [Preprint](https://doi.org/10.1101/2022.11.21.517407), [Paper](https://doi.org/10.1093/bioinformatics/btad198) ]

- [**CTCF**](https://bioconductor.org/packages/CTCF) - Genomic coordinates of FIMO-predicted CTCF binding sites with motif MA0139.1 (JASPAR).
<br>[ [Bioconductor](https://bioconductor.org/packages/CTCF/), [GitHub](https://github.com/mdozmorov/CTCF), [Paper](https://doi.org/10.1093/bioadv/vbac097) ]

- [**TADCompare**](https://bioconductor.org/packages/TADCompare/) - Differential and time course analysis of topologically associating domains
<br>[ [Bioconductor](https://bioconductor.org/packages/TADCompare/), [GitHub](https://github.com/dozmorovlab/TADCompare), [Paper](https://doi.org/10.3389/fgene.2020.00158) ]

- [**SpectralTAD**](https://bioconductor.org/packages/SpectralTAD/) - Calling topologically associating domains (TADs) using spectral clustering
<br>[ [Bioconductor](https://bioconductor.org/packages/SpectralTAD/), [GitHub](https://github.com/dozmorovlab/SpectralTAD), [Preprint](https://www.biorxiv.org/content/10.1101/549170v3), [Paper](https://doi.org/10.1186/s12859-020-03652-w) ]

- [**multiHiCcompare**](https://bioconductor.org/packages/multiHiCcompare/) - Joint normalization of multiple Hi-C datasets and comparative analysis of complex Hi-C experiments
<br>[ [Bioconductor](https://bioconductor.org/packages/multiHiCcompare/), [GitHub](https://github.com/dozmorovlab/multiHiCcompare), [Paper](https://doi.org/10.1093/bioinformatics/btz048) ]

- [**HiCcompare**](https://bioconductor.org/packages/HiCcompare/) - Joint normalization and differential analysis of pairs of chromatin interaction matrices obtained from Hi-C sequencing
<br>[ [Bioconductor](https://bioconductor.org/packages/HiCcompare/), [GitHub](https://github.com/dozmorovlab/HiCcompare), [Preprint](https://www.biorxiv.org/content/10.1101/147850v2), [Paper](https://doi.org/10.1186/s12859-018-2288-x) ]

- [**HMP2Data**](https://bioconductor.org/packages/HMP2Data/) - Data from the integrative Human Microbiome Project (HMP2)
<br>[ [Bioconductor](https://bioconductor.org/packages/HMP2Data/), [GitHub](https://github.com/dozmorovlab/HMP2Data) ]

## Other software

- [**GenomeRunner**](https://github.com/mdozmorov/genomerunner_web) - A web server and a standalone tool for enrichment analysis of genomic regions in epigenomic annotations
<br>[ [GitHub](https://github.com/mdozmorov/genomerunner_web), [SourceForge](https://sourceforge.net/p/genomerunner), [Paper1](https://doi.org/10.1093/bioinformatics/btw169), [Paper2](https://doi.org/10.1093/bioinformatics/btr666) ]

- [**lrcde**](https://github.com/mdozmorov/lrcde.dev) - An R package for cell type-specific deconvolution and differential gene expression analysis
<br>[ [GitHub](https://github.com/mdozmorov/lrcde.dev), [Paper](https://doi.org/10.1186/s12859-016-1226-z) ]

## Contributor

- [**nullranges**](https://bioconductor.org/packages/nullranges) - Generation of null ranges via bootstrapping or covariate matching.
<br>[ [Bioconductor](https://bioconductor.org/packages/nullranges/), [Website](https://nullranges.github.io/nullranges/), [Paper: bootRanges](https://doi.org/10.1093/bioinformatics/btad190), [Paper: matchRanges](https://doi.org/10.1093/bioinformatics/btad197) ]

## GitHub stats

<img alt="GitHub statistics for mdozmorov" src="https://raw.githubusercontent.com/mdozmorov/GitHub_metrics/master/github-metrics.svg" height="200">
