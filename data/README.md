# Input data

The scripts read their inputs from this folder. The files are not committed.

| File | Source | SHA-256 |
|---|---|---|
| `khipu.db` | [Open Khipu Repository 2.1.0](https://github.com/khipulab/open-khipu-repository/tree/1b9c8661f277c3764c7e3ec9935eeac3fbbe5970) | `607913034a0f478c5c792025d0c3cab8a9a8f05223ed6bc9c2990122a8c1c4db` |
| `maestro_cuerdas.csv` | [What the khipus add up to, v2.1.2](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6) | `9f7b61bc85f76c47186692d514d59fbc465967df18eebd918371d91a732fdac1` |
| `m_13.html` | [Khipu Field Guide recitation](https://www.khipufieldguide.com/textosbook/recitations/m_13.html), saved as page source. Only the Chucuito comparison needs it. | `f2035375fcd0a4104c641cddaa466853a2bd134fb21727a7b3368b0d56fd5a06` |

The CSV checksum is for LF line endings. The CSV in the source archive uses CRLF and yields the same results. The HTML checksum is also for LF line endings.

From the repository root, download the first two from pinned revisions:

```sh
curl -fL -o data/khipu.db https://raw.githubusercontent.com/khipulab/open-khipu-repository/1b9c8661f277c3764c7e3ec9935eeac3fbbe5970/data/khipu.db
curl -fL -o data/maestro_cuerdas.csv https://raw.githubusercontent.com/dariodemh/quipus/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/36_corpus_maestro/maestro_cuerdas.csv
```
