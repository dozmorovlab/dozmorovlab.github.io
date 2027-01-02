# Dozmorov Lab website

Source of <https://dozmorovlab.github.io/>, built with [Jekyll](https://jekyllrb.com) by GitHub Pages.

## Preview

```sh
./preview.sh
```

Open <http://localhost:4000>. Stop with Ctrl-C. The script uses `jekyll` if it is installed,
otherwise the copy in `vendor/`. With the `vendor/` copy, restart the script to see your edits.

## Update

Most updates are edits to one file in `_data`. Copy an existing entry and change it.

| To change | Edit |
|---|---|
| Publications | `_data/publications.yml` |
| News on the home page | `_data/news.yml` |
| Software | `_data/software.yml`, images in `assets/img/software` |
| Alumni | `_data/alumni.yml`, photos in `media/people` |
| Courses, workshops | `_data/courses.yml`, `_data/workshops.yml` |
| Numbers on the home page | `index.html` |
| Research, principal investigator, positions | `research.html`, `members.html`, `join.html` |
| Menu | `_config.yml` |
| Colors, light and dark | top of `assets/css/site.css` |

### Add a paper

Add it at the top of `_data/publications.yml`. The home page picks up the four newest `lead` papers.

```yaml
- title: "Title without a final period"
  authors: "Nguyen M, Tang S, Dozmorov MG*"   # * marks the corresponding author
  journal: "Bioinformatics"
  date: "2026 Nov 30"
  year: 2026
  type: lead            # lead, equal, collaborative, or chapter
  preprint: true        # only if not yet published in a journal
  doi: "10.1093/bioinformatics/btag892"
  pmid: "43108756"
  note: "Co-first author"   # optional
  links:                    # optional
    - { name: "GitHub", url: "https://github.com/dozmorovlab/EpiTADformer" }
```

When a preprint is published, update its entry and move the preprint DOI to `links`.

## Artwork

The contact map on the home page is simulated by `scripts/contact_map.py`. Fonts are
[IBM Plex](https://github.com/IBM/plex) under the SIL Open Font License.
