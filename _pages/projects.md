---
layout: page
permalink: /projects/
title: Research Themes
nav: true
nav_order: 2
---

<style>
  .theme-reveal {
    opacity: 0;
    transform: translateY(35px);
    transition: opacity 0.85s ease-out, transform 0.85s ease-out;
  }
  .theme-reveal.visible {
    opacity: 1;
    transform: translateY(0);
  }
</style>

<!-- Mini-indice rapido per saltare ai temi -->
<div class="mb-5">
  <strong>Themes:</strong>
  <a href="#hydrogen-cycle" class="mx-2" style="text-decoration: underline;">Polar Hydrogen Cycle</a> &bull;
  <a href="#origin-of-life" class="mx-2" style="text-decoration: underline;">Origin of Life</a> &bull;
  <a href="#astrochemistry" class="mx-2" style="text-decoration: underline;">Astrochemistry</a> &bull;
  <a href="#philosophy" class="mx-2" style="text-decoration: underline;">Philosophy of (Astro)Biology</a>
</div>

<hr style="border-color: rgba(255,255,255,0.3);">

<!-- TEMA 1 -->
<section id="hydrogen-cycle" class="row my-5 py-4 theme-reveal">
  <div class="col-md-4 mb-3">
    <h2 style="text-transform: uppercase; letter-spacing: 1px; font-weight: 700;">Biogeochemical Hydrogen Cycle in Polar Environments</h2>
  </div>
  <div class="col-md-8">
    <p>
      Molecular hydrogen (H<sub>2</sub>) is a key energy source for microbial life in oligotrophic and extreme ecosystems. My PhD research investigates the biogeochemical cycling of hydrogen in polar environments, aiming to clarify the ecological and metabolic role of microorganisms in regulating H<sub>2</sub> sources and sinks.
    </p>
    <ul class="list-unstyled mt-3">
      <li class="mb-2"><strong>Microbial Diversity &amp; Function:</strong> Taxonomic and functional characterization of polar microbial communities via environmental DNA extraction and metagenomic pipelines (16S rRNA and shotgun sequencing).</li>
      <li class="mb-2"><strong>Climate Change Feedbacks:</strong> Understanding how rapid warming and cryosphere transformations alter microbial hydrogen consumption and production in high-latitude ecosystems.</li>
    </ul>
  </div>
</section>

<hr style="border-color: rgba(255,255,255,0.3);">

<!-- TEMA 2 -->
<section id="origin-of-life" class="row my-5 py-4 theme-reveal">
  <div class="col-md-4 mb-3">
    <h2 style="text-transform: uppercase; letter-spacing: 1px; font-weight: 700;">Origin of Life and Emergence of the Genetic Code</h2>
  </div>
  <div class="col-md-8">
    <p>
      Understanding the transition from prebiotic geochemistry to Darwinian evolution requires reconstructing how informational polymers and metabolic networks co-evolved on the early Earth.
    </p>
    <ul class="list-unstyled mt-3">
      <li class="mb-2"><strong>Early Translation Systems:</strong> Investigating the structural and evolutionary origins of the genetic code, proto-ribosomal architectures, and the earliest peptide-nucleic acid interactions.</li>
      <li class="mb-2"><strong>Prebiotic Scenarios:</strong> Exploring plausible geochemical settings (such as hydrothermal systems and mineral surfaces) capable of driving prebiotic synthesis and molecular self-organization.</li>
    </ul>
  </div>
</section>

<hr style="border-color: rgba(255,255,255,0.3);">

<!-- TEMA 3 -->
<section id="astrochemistry" class="row my-5 py-4 theme-reveal">
  <div class="col-md-4 mb-3">
    <h2 style="text-transform: uppercase; letter-spacing: 1px; font-weight: 700;">Astrochemistry &amp; Search for Life in the Universe</h2>
  </div>
  <div class="col-md-8">
    <p>
      Complex organic molecules (COMs) detected in the interstellar medium and star-forming regions represent the chemical inventory from which planetary systems and prebiotic precursors originate.
    </p>
    <ul class="list-unstyled mt-3">
      <li class="mb-2"><strong>Radio Astronomy &amp; Spectroscopy:</strong> Analysis of spectral data cubes from the ALMA Radio Telescope (using MADCUBA) to trace the spatial distribution, excitation temperatures, and column densities of interstellar species in regions such as W51 and Orion KL.</li>
      <li class="mb-2"><strong>Galactic Habitability:</strong> Assessing the distribution of biogenic elements (such as phosphorus) across our Galactic neighborhood and evaluating biosignatures in extreme planetary analogs.</li>
    </ul>
  </div>
</section>

<hr style="border-color: rgba(255,255,255,0.3);">

<!-- TEMA 4 -->
<section id="philosophy" class="row my-5 py-4 theme-reveal">
  <div class="col-md-4 mb-3">
    <h2 style="text-transform: uppercase; letter-spacing: 1px; font-weight: 700;">Philosophy of (Astro)Biology</h2>
  </div>
  <div class="col-md-8">
    <p>
      Searching for life beyond Earth and reconstructing its deepest origins inevitably challenge our foundational biological definitions and epistemological frameworks.
    </p>
    <ul class="list-unstyled mt-3">
      <li class="mb-2"><strong>Defining Life &amp; Contingency:</strong> Conceptual analysis of what constitutes a living system, the "N = 1" problem in biology, and the interplay between historical contingency and universal physical-chemical constraints.</li>
      <li class="mb-2"><strong>Epistemology of Biosignatures:</strong> Critical examination of inferential criteria, false positives, and theoretical models used to detect life in deep time and extraterrestrial environments.</li>
    </ul>
  </div>
</section>

<script>
  document.addEventListener("DOMContentLoaded", function () {
    const sections = document.querySelectorAll(".theme-reveal");
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("visible");
          }
        });
      },
      { threshold: 0.15 }
    );
    sections.forEach((section) => observer.observe(section));
  });
</script>
